from data.simulator import TransactionSimulator
from aml_engine.features import FeatureExtractor
from aml_engine.ml_model import AMLAnomalyDetector

sim = TransactionSimulator(25)
txs = sim.generate_batch(200)

features = FeatureExtractor(txs).extract_wallet_features()

detector = AMLAnomalyDetector()
detector.train(features)

results = detector.score_wallets()

#print("TOTAL wallets:", len(results))
#print(results)

print("Top suspicious wallets:")

count = 0
for wallet, r in results.items():
    if r["is_suspicious"]:
        print(wallet, r)
        count += 1
    if count == 5:
        break
