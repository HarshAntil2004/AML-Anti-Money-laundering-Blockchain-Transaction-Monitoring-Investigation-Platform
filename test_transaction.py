from blockchain.wallet import Wallet
from blockchain.transaction import Transaction

alice = Wallet()
bob = Wallet()

tx = Transaction(alice.address, bob.address, 250)

tx.sign_transaction(alice)

print("Transaction hash:", tx.calculate_hash())
print("Is transaction valid?", tx.is_valid(alice))