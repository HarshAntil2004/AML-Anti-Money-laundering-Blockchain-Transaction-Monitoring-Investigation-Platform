# from fastapi import APIRouter
# from api.main import system

# router = APIRouter(prefix="/blocks", tags=["Blocks"])

# @router.get("")
# def get_blocks():
#     return [b.__dict__ for b in system.chain.chain]

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from db.database import get_session
from db.models import BlockDB

router = APIRouter(prefix="/blocks", tags=["Blocks"])


# @router.get("")
# async def get_blocks(session: AsyncSession = Depends(get_session)):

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
#                     "signature": (
#                         tx.signature.hex()
#                         if isinstance(tx.signature, bytes)
#                         else tx.signature
#                     ),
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

@router.get("")
async def get_blocks(
    limit: int = 20,
    session: AsyncSession = Depends(get_session),
):

    result = await session.execute(
        select(BlockDB)
        .options(
            selectinload(BlockDB.transactions),
            selectinload(BlockDB.aml_flags),
        )
        .order_by(BlockDB.id.desc())
        .limit(limit)
    )

    blocks = result.scalars().all()

    data = []

    for block in blocks:
        data.append({
            "index": block.index,
            "hash": block.hash,
            "previous_hash": block.previous_hash,
            "timestamp": block.timestamp,
            "transactions": [
                {
                    "sender": tx.sender,
                    "receiver": tx.receiver,
                    "amount": tx.amount,
                    "timestamp": tx.timestamp,
                    "signature": (
                        tx.signature.hex()
                        if isinstance(tx.signature, bytes)
                        else tx.signature
                    ),
                }
                for tx in block.transactions
            ],
            "aml_flags": [
                {
                    "wallet": f.wallet,
                    "score": f.score,
                    "suspicious": bool(f.suspicious),
                }
                for f in block.aml_flags
            ]
        })

    return data

