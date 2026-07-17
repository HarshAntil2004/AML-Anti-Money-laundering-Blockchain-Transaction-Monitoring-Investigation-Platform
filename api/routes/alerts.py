# from fastapi import APIRouter
# from api.main import system

# router = APIRouter(prefix="/alerts", tags=["Alerts"])

# @router.get("")
# def alerts():
#     return system.alerts

# from fastapi import APIRouter

# from api.main import system

# router = APIRouter(prefix="/alerts", tags=["Alerts"])


# @router.get("")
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


from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from db.database import get_session
from db.models import AMLFlagDB, TransactionDB, BlockDB

router = APIRouter(prefix="/alerts", tags=["Alerts"])


@router.get("")
async def alerts(session: AsyncSession = Depends(get_session)):

    # total blocks
    total_blocks = await session.scalar(
        select(func.count(BlockDB.id))
    )

    # total txs
    total_txs = await session.scalar(
        select(func.count(TransactionDB.id))
    )

    # all flagged wallets + max score
    flagged_q = await session.execute(
        select(
            AMLFlagDB.wallet,
            func.max(AMLFlagDB.score).label("score"),
        )
        .group_by(AMLFlagDB.wallet)
        .order_by(func.max(AMLFlagDB.score).desc())
    )

    flagged = flagged_q.all()

    suspicious_wallets = [
        {"wallet": w, "score": s}
        for w, s in flagged
    ]

    return {
        "total_blocks": total_blocks or 0,
        "total_transactions": total_txs or 0,
        "flagged_wallet_count": len(suspicious_wallets),
        "top_flagged_wallets": suspicious_wallets[:10],
    }