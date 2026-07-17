import time
import json
import hashlib


class Transaction:
    def __init__(self, sender, receiver, amount, signature=None):
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.timestamp = time.time()
        self.signature = signature

    def to_dict(self):
        return {
            "sender": self.sender,
            "receiver": self.receiver,
            "amount": self.amount,
            "timestamp": self.timestamp,
        }

    def calculate_hash(self):
        tx_string = json.dumps(self.to_dict(), sort_keys=True).encode()
        return hashlib.sha256(tx_string).hexdigest()

    def sign_transaction(self, wallet):
        tx_hash = self.calculate_hash().encode()
        self.signature = wallet.sign(tx_hash)

    def is_valid(self, wallet):
        if not self.signature:
            return False

        tx_hash = self.calculate_hash().encode()
        return wallet.verify(self.signature, tx_hash)
