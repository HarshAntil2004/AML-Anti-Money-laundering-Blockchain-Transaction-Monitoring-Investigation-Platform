from blockchain.wallet import Wallet
from blockchain.transaction import Transaction
from blockchain.chain import Blockchain

alice = Wallet()
bob = Wallet()

bc = Blockchain()

tx1 = Transaction(alice.address, bob.address, 100)
tx1.sign_transaction(alice)

bc.add_transaction(tx1)
bc.mine_pending_transactions()

print("Blockchain valid?", bc.is_chain_valid())
print("Chain length:", len(bc.chain))
