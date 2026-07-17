from collections import defaultdict


class FeatureExtractor:
    def __init__(self, transactions):
        self.transactions = transactions

    def extract_wallet_features(self):
        stats = defaultdict(lambda: {
            "sent": 0,
            "received": 0,
            "tx_count": 0,
        })

        for tx in self.transactions:
            stats[tx.sender]["sent"] += tx.amount
            stats[tx.sender]["tx_count"] += 1

            stats[tx.receiver]["received"] += tx.amount
            stats[tx.receiver]["tx_count"] += 1

        return stats
