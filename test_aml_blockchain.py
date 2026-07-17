from data.simulator import TransactionSimulator
from blockchain.aml_blockchain import AMLBlockchain

sim = TransactionSimulator(30)
txs = sim.generate_batch(300)

system = AMLBlockchain()
block = system.add_transactions_with_aml(txs)

print("Block mined:")
print(block)

print("\nSuspicious wallets in block:")
print(block.aml_flags)

