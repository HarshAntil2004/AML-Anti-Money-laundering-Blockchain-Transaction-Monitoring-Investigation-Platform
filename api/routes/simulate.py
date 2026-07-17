# from fastapi import APIRouter
# from api.main import system, clean
# from data.simulator import TransactionSimulator

# router = APIRouter(prefix="/simulate", tags=["Simulate"])

# @router.post("")
# def simulate():
#     sim = TransactionSimulator(30)
#     txs = sim.generate_batch(300)

#     block = system.add_transactions_with_aml(txs)

#     response = {
#         "index": block.index,
#         "hash": block.hash,
#         "previous_hash": block.previous_hash,
#         "transactions": block.transactions,
#         "aml_flags": block.aml_flags,
#     }

#     return clean(response)

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from blockchain.transaction import Transaction
from data.simulator import TransactionSimulator
from db.database import get_session
from db.models import BlockDB, TransactionDB, AMLFlagDB
from api.main import system, clean

router = APIRouter(prefix="/simulate", tags=["Simulate"])


@router.post("")
async def simulate(session: AsyncSession = Depends(get_session)):

    sim = TransactionSimulator(30)
    txs = sim.generate_batch(300)

    block = system.add_transactions_with_aml(txs)

    # -------------------------------
    # SAVE BLOCK TO DATABASE
    # -------------------------------

    block_db = BlockDB(
        index=block.index,
        hash=block.hash,
        previous_hash=block.previous_hash,
        timestamp=block.timestamp,
    )

    session.add(block_db)
    await session.flush()

    # save transactions
    for tx in block.transactions:
        session.add(
            TransactionDB(
                sender=tx.sender,
                receiver=tx.receiver,
                amount=tx.amount,
                timestamp=tx.timestamp,
                signature=tx.signature,
                block_id=block_db.id,
            )
        )

    # save AML flags
    for wallet, info in block.aml_flags.items():
        session.add(
            AMLFlagDB(
                wallet=wallet,
                score=float(info["score"]),
                suspicious=int(info["is_suspicious"]),
                block_id=block_db.id,
            )
        )

    await session.commit()

    response = {
        "index": block.index,
        "hash": block.hash,
        "previous_hash": block.previous_hash,
        "transactions": [tx.__dict__ for tx in block.transactions],
        "aml_flags": block.aml_flags,
    }

    return clean(response)
