import random
from blockchain.wallet import Wallet
from blockchain.transaction import Transaction


class TransactionSimulator:
    def __init__(self, num_wallets=20):
        self.wallets = [Wallet() for _ in range(num_wallets)]

    def random_transaction(self):
        sender = random.choice(self.wallets)
        receiver = random.choice(self.wallets)

        while receiver.address == sender.address:
            receiver = random.choice(self.wallets)

        amount = random.randint(1, 500)

        tx = Transaction(sender.address, receiver.address, amount)
        tx.sign_transaction(sender)

        return tx

    def generate_batch(self, n=50):
        return [self.random_transaction() for _ in range(n)]
