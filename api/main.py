import numpy as np
import threading
import time
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import get_session
from db.database import engine, Base
from fastapi.responses import JSONResponse
from fastapi import FastAPI
from blockchain.aml_blockchain import AMLBlockchain
from data.simulator import TransactionSimulator
from db.database import async_session
from db.models import BlockDB, TransactionDB, AMLFlagDB
import asyncio
from api.core import system, clean



app = FastAPI(title="AML Blockchain Engine")


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.on_event("startup")
async def launch_miner():
    asyncio.create_task(background_miner())



# system = AMLBlockchain()

async def background_miner():
    while True:
        sim = TransactionSimulator(20)
        txs = sim.generate_batch(200)

        block = system.add_transactions_with_aml(txs)

        async with async_session() as session:
            db_block = BlockDB(
                index=block.index,
                hash=block.hash,
                previous_hash=block.previous_hash,
            )
            session.add(db_block)
            await session.flush()

            for tx in block.transactions:
                session.add(
                    TransactionDB(
                        sender=tx.sender,
                        receiver=tx.receiver,
                        amount=tx.amount,
                        timestamp=tx.timestamp,
                        signature=tx.signature,
                        block_id=db_block.id,
                    )
                )

            await session.commit()

        await asyncio.sleep(10)



# from blockchain.transaction import Transaction

# def clean(obj):
#     if isinstance(obj, dict):
#         return {k: clean(v) for k, v in obj.items()}

#     elif isinstance(obj, list):
#         return [clean(i) for i in obj]

#     elif isinstance(obj, bytes):
#         return obj.hex()

#     elif isinstance(obj, np.generic):
#         return obj.item()

#     elif isinstance(obj, Transaction):
#         return obj.__dict__

#     else:
#         return obj


# @app.post("/simulate")
# async def simulate(session: AsyncSession = Depends(get_session)):

#     sim = TransactionSimulator(30)
#     txs = sim.generate_batch(300)

#     block = system.add_transactions_with_aml(txs)

#     # -------------------------------
#     # SAVE BLOCK TO DATABASE
#     # -------------------------------

#     block_db = BlockDB(
#         index=block.index,
#         hash=block.hash,
#         previous_hash=block.previous_hash,
#         timestamp=block.timestamp,
#     )

#     session.add(block_db)
#     await session.flush()

#     # save transactions
#     for tx in block.transactions:
#         session.add(
#             TransactionDB(
#                 sender=tx.sender,
#                 receiver=tx.receiver,
#                 amount=tx.amount,
#                 timestamp=tx.timestamp,
#                 signature=tx.signature,
#                 block_id=block_db.id,
#             )
#         )

#     # save AML flags
#     for wallet, info in block.aml_flags.items():
#         session.add(
#             AMLFlagDB(
#                 wallet=wallet,
#                 score=float(info["score"]),
#                 suspicious=int(info["is_suspicious"]),
#                 block_id=block_db.id,
#             )
#         )

#     await session.commit()

#     # -------------------------------
#     # RESPONSE
#     # -------------------------------

#     response = {
#         "index": block.index,
#         "hash": block.hash,
#         "previous_hash": block.previous_hash,
#         "transactions": [tx.__dict__ for tx in block.transactions],
#         "aml_flags": block.aml_flags,
#     }

#     return JSONResponse(content=clean(response))




# @app.get("/chain")
# def chain():
#     return [b.__dict__ for b in system.chain.chain]



@app.get("/chain")
async def get_chain():

    chain_data = []

    for block in system.chain.chain:

        serialized_txs = []

        for tx in block.transactions:

            serialized_txs.append({
                "sender": tx.sender,
                "receiver": tx.receiver,
                "amount": tx.amount,
                "timestamp": tx.timestamp,
                "signature": (
                    tx.signature.hex()
                    if isinstance(tx.signature, bytes)
                    else tx.signature
                ),
            })

        chain_data.append({
            "index": block.index,
            "timestamp": block.timestamp,
            "hash": block.hash,
            "previous_hash": block.previous_hash,
            "nonce": block.nonce,
            "transactions": serialized_txs,
        })

    return {
        "length": len(chain_data),
        "chain": chain_data,
    }

# @app.get("/alerts")
# def alerts():
#     chain = system.chain.chain

#     wallet_scores = {}
#     suspicious = {}

#     total_txs = 0

#     for block in chain:
#         total_txs += len(block.transactions)

#         for wallet, info in block.aml_flags.items():
#             score = float(info["score"])
#             wallet_scores[wallet] = max(score, wallet_scores.get(wallet, 0))

#             if info["is_suspicious"]:
#                 suspicious[wallet] = score

#     top_wallets = sorted(
#         suspicious.items(),
#         key=lambda x: x[1],
#         reverse=True
#     )[:10]

#     return {
#         "total_blocks": len(chain),
#         "total_transactions": total_txs,
#         "suspicious_wallet_count": len(suspicious),
#         "top_suspicious_wallets": [
#             {"wallet": w, "score": s}
#             for w, s in top_wallets
#         ],
#         "last_block_hash": chain[-1].hash if chain else None,
#     }

# @app.get("/blocks")
# async def get_blocks(session: AsyncSession = Depends(get_session)):

#     from sqlalchemy import select
#     from sqlalchemy.orm import selectinload

#     result = await session.execute(
#         select(BlockDB)
#         .options(
#             selectinload(BlockDB.transactions),
#             selectinload(BlockDB.aml_flags),
#         )
#     )

#     blocks = result.scalars().all()

#     data = []

#     for block in blocks:
#         data.append({
#             "index": block.index,
#             "hash": block.hash,
#             "previous_hash": block.previous_hash,
#             "timestamp": block.timestamp,
#             "transactions": [
#                 {
#                     "sender": tx.sender,
#                     "receiver": tx.receiver,
#                     "amount": tx.amount,
#                     "timestamp": tx.timestamp,
#                     "signature": tx.signature.hex() if isinstance(tx.signature, bytes) else tx.signature,
#                 }
#                 for tx in block.transactions
#             ],
#             "aml_flags": [
#                 {
#                     "wallet": f.wallet,
#                     "score": f.score,
#                     "suspicious": bool(f.suspicious),
#                 }
#                 for f in block.aml_flags
#             ]
#         })

#     return data

# from api.routes import investigate
# app.include_router(investigate.router)

from api.routes import simulate, blocks, alerts, investigate

app.include_router(simulate.router)
app.include_router(blocks.router)
app.include_router(alerts.router)
app.include_router(investigate.router)

from fastapi.staticfiles import StaticFiles

app.mount("/ui", StaticFiles(directory="ui"), name="ui")
