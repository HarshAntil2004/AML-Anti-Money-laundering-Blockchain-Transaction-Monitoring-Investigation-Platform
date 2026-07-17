from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from sqlalchemy import or_
from collections import defaultdict

from db.database import get_session
from db.models import TransactionDB, AMLFlagDB, BlockDB

from aml.layering import detect_layering as aml_detect_layering
from aml.rings import detect_transaction_rings


router = APIRouter(prefix="/investigate", tags=["Investigations"])


# =====================================================
# WALLET PROFILE
# =====================================================

@router.get("/wallet/{address}")
async def wallet_profile(address: str, session: AsyncSession = Depends(get_session)):

    tx_count = await session.scalar(
        select(func.count()).select_from(TransactionDB).where(
            (TransactionDB.sender == address) |
            (TransactionDB.receiver == address)
        )
    )

    volume = await session.scalar(
        select(func.sum(TransactionDB.amount)).where(
            (TransactionDB.sender == address) |
            (TransactionDB.receiver == address)
        )
    )

    flags = await session.execute(
        select(AMLFlagDB).where(AMLFlagDB.wallet == address)
    )

    blocks = [f.block_id for f in flags.scalars().all()]

    return {
        "wallet": address,
        "transaction_count": tx_count or 0,
        "total_volume": volume or 0,
        "flagged_blocks": blocks,
    }


# =====================================================
# TOP RISKY
# =====================================================

@router.get("/top")
async def top_risky(limit: int = 10, session: AsyncSession = Depends(get_session)):

    result = await session.execute(
        select(
            AMLFlagDB.wallet,
            func.max(AMLFlagDB.score).label("score"),
            func.count().label("flags"),
        )
        .group_by(AMLFlagDB.wallet)
        .order_by(func.max(AMLFlagDB.score).desc())
        .limit(limit)
    )

    return [
        {
            "wallet": r.wallet,
            "max_score": r.score,
            "flag_count": r.flags,
        }
        for r in result.all()
    ]


# =====================================================
# FLOW GRAPH
# =====================================================

@router.get("/flow/{wallet}")
async def trace_flow(
    wallet: str,
    depth: int = 3,
    session: AsyncSession = Depends(get_session),
):

    visited = set()
    frontier = {wallet}

    edges = []
    nodes = {wallet}

    for _ in range(depth):
        next_frontier = set()

        for w in frontier:

            stmt = select(TransactionDB).where(
                (TransactionDB.sender == w)
                | (TransactionDB.receiver == w)
            )

            result = await session.execute(stmt)
            txs = result.scalars().all()[:40]

            for tx in txs:

                nodes.add(tx.receiver)

                edges.append({
                    "from": tx.sender,
                    "to": tx.receiver,
                    "amount": tx.amount,
                    "timestamp": tx.timestamp,
                    "tx_id": tx.id,
                })

                if tx.receiver not in visited:
                    next_frontier.add(tx.receiver)

            visited.add(w)

        frontier = next_frontier

    return {
        "start_wallet": wallet,
        "depth": depth,
        "wallets": list(nodes),
        "edges": edges,
    }


# =====================================================
# WALLET RISK
# =====================================================
from datetime import datetime


def ts_to_iso(timestamp: float | None):
    if not timestamp:
        return None
    return datetime.utcfromtimestamp(timestamp).isoformat() + "Z"


@router.get("/risk/{wallet}")
async def wallet_risk(
    wallet: str,
    session: AsyncSession = Depends(get_session),
):
    from sqlalchemy import select, func

    # -------------------------
    # TX STATS
    # -------------------------
    tx_q = await session.execute(
        select(
            func.count(TransactionDB.id),
            func.sum(TransactionDB.amount),
            func.min(TransactionDB.timestamp),
            func.max(TransactionDB.timestamp),
        )
        .where(
            (TransactionDB.sender == wallet)
            | (TransactionDB.receiver == wallet)
        )
    )

    tx_count, volume, first_seen, last_seen = tx_q.one()

    # -------------------------
    # AML STATS
    # -------------------------
    aml_q = await session.execute(
        select(
            func.count(AMLFlagDB.id),
            func.max(AMLFlagDB.score),
        ).where(AMLFlagDB.wallet == wallet)
    )

    flag_count, max_score = aml_q.one()

    # -------------------------
    # BLOCKS INVOLVED
    # -------------------------
    blocks_q = await session.execute(
        select(BlockDB.index)
        .join(AMLFlagDB)
        .where(AMLFlagDB.wallet == wallet)
    )

    blocks = [b for b, in blocks_q.all()]

    # -------------------------
    # RISK TIER
    # -------------------------
    if max_score and max_score > 0.8:
        tier = "HIGH"
    elif max_score and max_score > 0.5:
        tier = "MEDIUM"
    else:
        tier = "LOW"

    # -------------------------
    # RESPONSE
    # -------------------------
    return {
        "wallet": wallet,
        "transaction_count": tx_count or 0,
        "total_volume": float(volume or 0),
        "flag_count": flag_count or 0,
        "max_score": float(max_score or 0),
        "blocks": blocks,
        "first_seen": ts_to_iso(first_seen),
        "last_seen": ts_to_iso(last_seen),
        "risk_level": tier,
    }


# =====================================================
# RINGS (AML ENGINE)
# =====================================================

# @router.get("/rings")
# async def detect_rings(
#     min_edges: int = 5,
#     session: AsyncSession = Depends(get_session),
# ):
#     """
#     Detect circular transaction paths between wallets.
#     """

#     # load all tx edges
#     tx_q = await session.execute(
#         select(
#             TransactionDB.sender,
#             TransactionDB.receiver,
#             TransactionDB.amount,
#         )
#     )

#     rows = tx_q.all()

#     # build adjacency
#     graph = {}
#     for s, r, amt in rows:
#         graph.setdefault(s, []).append(r)

#     rings = []

#     # naive DFS cycle detection
#     def dfs(start, current, path):
#         if len(path) > min_edges:
#             return

#         for nxt in graph.get(current, []):
#             if nxt == start and len(path) >= 3:
#                 rings.append(path + [start])
#             elif nxt not in path:
#                 dfs(start, nxt, path + [nxt])

#     for wallet in graph.keys():
#         dfs(wallet, wallet, [wallet])

#     return {
#         "min_edges": min_edges,
#         "rings_found": len(rings),
#         "rings": rings[:20],
#     }
@router.get("/rings")
async def detect_laundering_rings(
    min_edges: int = 5,
    limit: int = 3000,
    session: AsyncSession = Depends(get_session),
):
    """
    Detect transaction clusters — limited to recent txs for speed.
    """

    from collections import defaultdict
    from sqlalchemy import select

    q = await session.execute(
        select(TransactionDB)
        .order_by(TransactionDB.timestamp.desc())
        .limit(limit)
    )

    txs = q.scalars().all()

    graph = defaultdict(lambda: defaultdict(int))
    volume = defaultdict(lambda: defaultdict(float))

    for tx in txs:
        graph[tx.sender][tx.receiver] += 1
        volume[tx.sender][tx.receiver] += tx.amount

    visited = set()
    rings = []

    for w in list(graph.keys())[:200]:

        if w in visited:
            continue

        stack = [w]
        component = set()

        while stack and len(component) < 50:
            cur = stack.pop()

            if cur in component:
                continue

            component.add(cur)
            visited.add(cur)

            for nxt in graph[cur]:
                if nxt not in component:
                    stack.append(nxt)

        internal_edges = 0
        total_volume = 0

        wallets = list(component)

        for a in wallets:
            for b in wallets:
                if b in graph[a]:
                    internal_edges += graph[a][b]
                    total_volume += volume[a][b]

        if internal_edges >= min_edges and len(wallets) >= 3:
            rings.append({
                "wallets": wallets,
                "internal_tx_count": internal_edges,
                "total_volume": round(total_volume, 2),
                "risk": "HIGH" if internal_edges > 20 else "MEDIUM",
            })

    return {
        "txs_scanned": len(txs),
        "rings_found": len(rings),
        "rings": rings[:10],
    }


# =====================================================
# LAYERING (AML ENGINE)
# =====================================================

@router.get("/layering")
async def detect_layering_endpoint(
    min_hops: int = 3,
    window_sec: int = 600,
    min_amount: float = 100,
    session: AsyncSession = Depends(get_session),
):
    """
    Detect rapid multi-hop transfers = layering behavior.
    """

    tx_q = await session.execute(
        select(
            TransactionDB.sender,
            TransactionDB.receiver,
            TransactionDB.amount,
            TransactionDB.timestamp,
        )
        .where(TransactionDB.amount >= min_amount)
        .order_by(TransactionDB.timestamp)
    )

    rows = tx_q.all()

    suspicious = []

    # sliding chain detector
    for i in range(len(rows)):
        chain = [rows[i]]

        for j in range(i + 1, len(rows)):
            last = chain[-1]

            if (
                rows[j][0] == last[1]
                and rows[j][3] - last[3] <= window_sec
            ):
                chain.append(rows[j])

                if len(chain) >= min_hops:
                    suspicious.append(chain)
            else:
                break

    formatted = []
    for chain in suspicious[:20]:
        formatted.append(
            [
                {
                    "from": c[0],
                    "to": c[1],
                    "amount": c[2],
                    "timestamp": c[3],
                }
                for c in chain
            ]
        )

    return {
        "min_hops": min_hops,
        "window_sec": window_sec,
        "min_amount": min_amount,
        "chains_found": len(formatted),
        "chains": formatted,
    }

# =====================================================
# SAR
# =====================================================

@router.get("/sar/{wallet}")
async def generate_sar(
    wallet: str,
    session: AsyncSession = Depends(get_session),
):

    from sqlalchemy import select, func, or_

    score = 0
    reasons = []

    # -----------------------
    # Transactions
    # -----------------------
    tx_q = await session.execute(
        select(
            func.count(),
            func.sum(TransactionDB.amount),
        ).where(
            or_(
                TransactionDB.sender == wallet,
                TransactionDB.receiver == wallet,
            )
        )
    )

    tx_count, total_volume = tx_q.first() or (0, 0)

    # -----------------------
    # AML Flags
    # -----------------------
    flag_q = await session.execute(
        select(func.count())
        .select_from(AMLFlagDB)
    )

    flag_count = flag_q.scalar() or 0

    if flag_count > 0:
        score += 40
        reasons.append("AML flags detected")

    if tx_count > 200:
        score += 10
        reasons.append("High transaction count")

    if total_volume and total_volume > 50_000:
        score += 10
        reasons.append("High transaction volume")

    # -----------------------
    # Severity
    # -----------------------
    if score >= 80:
        severity = "CRITICAL"
    elif score >= 60:
        severity = "HIGH"
    elif score >= 30:
        severity = "MEDIUM"
    else:
        severity = "LOW"

    return {
        "wallet": wallet,
        "sar_score": score,
        "severity": severity,
        "tx_count": tx_count,
        "total_volume": float(total_volume or 0),
        "reasons": reasons,
    }



# =====================================================
# SUMMARY
# =====================================================

@router.get("/summary")
async def aml_summary(session: AsyncSession = Depends(get_session)):

    wallet_count = await session.scalar(
        select(func.count(func.distinct(TransactionDB.sender)))
    )

    flagged_wallets = await session.scalar(
        select(func.count(func.distinct(AMLFlagDB.wallet)))
    )

    total_txs = await session.scalar(
        select(func.count(TransactionDB.id))
    )

    return {
        "wallets_seen": wallet_count or 0,
        "total_transactions": total_txs or 0,
        "flagged_wallets": flagged_wallets or 0,
    }


# =====================================================
# BULK RISK
# =====================================================

@router.get("/risk-bulk")
async def bulk_wallet_risk(
    wallets: list[str] = Query(...),
    session: AsyncSession = Depends(get_session),
):

    results = {}

    for wallet in wallets:

        try:

            tx_q = await session.execute(
                select(
                    func.count(TransactionDB.id),
                    func.sum(TransactionDB.amount),
                    func.min(TransactionDB.timestamp),
                    func.max(TransactionDB.timestamp),
                )
                .where(
                    (TransactionDB.sender == wallet)
                    | (TransactionDB.receiver == wallet)
                )
            )

            tx_count, volume, first_seen, last_seen = tx_q.one()

            aml_q = await session.execute(
                select(
                    func.count(AMLFlagDB.id),
                    func.max(AMLFlagDB.score),
                ).where(AMLFlagDB.wallet == wallet)
            )

            flag_count, max_score = aml_q.one()

            blocks_q = await session.execute(
                select(BlockDB.index)
                .join(AMLFlagDB)
                .where(AMLFlagDB.wallet == wallet)
            )

            blocks = [b for b, in blocks_q.all()]

            if max_score and max_score > 0.8:
                tier = "HIGH"
            elif max_score and max_score > 0.5:
                tier = "MEDIUM"
            else:
                tier = "LOW"

            results[wallet] = {
                "wallet": wallet,
                "transaction_count": tx_count or 0,
                "total_volume": float(volume or 0),
                "flag_count": flag_count or 0,
                "max_score": float(max_score or 0),
                "blocks": blocks,
                "first_seen": first_seen,
                "last_seen": last_seen,
                "risk_level": tier,
            }

        except Exception as e:
            results[wallet] = {"error": str(e)}

    return results


@router.get("/dashboard")
async def aml_dashboard(session: AsyncSession = Depends(get_session)):

    # total txs
    total_txs = await session.scalar(
        select(func.count(TransactionDB.id))
    )

    # total wallets
    wallets = await session.execute(
        select(TransactionDB.sender)
        .union(select(TransactionDB.receiver))
    )

    wallet_set = {w for w, in wallets.all()}

    # flagged wallets
    flagged_wallets = await session.scalar(
        select(func.count(func.distinct(AMLFlagDB.wallet)))
    )

    # blocks
    total_blocks = await session.scalar(
        select(func.count(BlockDB.id))
    )

    # SAR severity breakdown
    high_risk = await session.scalar(
        select(func.count(func.distinct(AMLFlagDB.wallet)))
        .where(AMLFlagDB.score > 0.8)
    )

    medium_risk = await session.scalar(
        select(func.count(func.distinct(AMLFlagDB.wallet)))
        .where(
            (AMLFlagDB.score > 0.5)
            & (AMLFlagDB.score <= 0.8)
        )
    )

    low_risk = await session.scalar(
        select(func.count(func.distinct(AMLFlagDB.wallet)))
        .where(AMLFlagDB.score <= 0.5)
    )

    # Top wallets
    top = await session.execute(
        select(
            AMLFlagDB.wallet,
            func.max(AMLFlagDB.score).label("score"),
            func.count().label("flags"),
        )
        .group_by(AMLFlagDB.wallet)
        .order_by(func.max(AMLFlagDB.score).desc())
        .limit(10)
    )

    return {
        "total_transactions": total_txs or 0,
        "total_wallets": len(wallet_set),
        "flagged_wallets": flagged_wallets or 0,
        "total_blocks": total_blocks or 0,
        "risk_breakdown": {
            "high": high_risk or 0,
            "medium": medium_risk or 0,
            "low": low_risk or 0,
        },
        "top_wallets": [
            {
                "wallet": r.wallet,
                "max_score": float(r.score),
                "flags": r.flags,
            }
            for r in top.all()
        ],
    }
