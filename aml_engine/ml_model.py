import numpy as np


class AMLAnomalyDetector:
    def __init__(self, threshold=1.5):
        self.threshold = threshold

    def train(self, feature_dict):
        self.wallet_ids = list(feature_dict.keys())

        X = []
        for w in self.wallet_ids:
            s = feature_dict[w]
            X.append([
                s["sent"],
                s["received"],
                s["tx_count"],
            ])

        self.X = np.array(X)

        self.means = self.X.mean(axis=0)
        self.stds = self.X.std(axis=0) + 1e-6

    def score_wallets(self):
        z_scores = np.abs((self.X - self.means) / self.stds)

        combined = z_scores.mean(axis=1)

        results = {}
        for i, wid in enumerate(self.wallet_ids):
            results[wid] = {
                "score": float(combined[i]),
                "is_suspicious": combined[i] > self.threshold,
            }

        return results
