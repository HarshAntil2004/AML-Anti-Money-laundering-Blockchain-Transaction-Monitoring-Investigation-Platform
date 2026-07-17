from data.simulator import TransactionSimulator
from aml_engine.features import FeatureExtractor
from aml_engine.graph import TransactionGraph

sim = TransactionSimulator(15)
txs = sim.generate_batch(50)

fe = FeatureExtractor(txs)
stats = fe.extract_wallet_features()

print("Wallet stats (sample):")
for i, (wallet, s) in enumerate(stats.items()):
    if i == 5:
        break
    print(wallet, s)

graph = TransactionGraph(txs).build()
print("Graph nodes:", graph.number_of_nodes())
print("Graph edges:", graph.number_of_edges())
