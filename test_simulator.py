from data.simulator import TransactionSimulator

sim = TransactionSimulator(10)

batch = sim.generate_batch(5)

for tx in batch:
    print(tx.sender, "->", tx.receiver, tx.amount)
