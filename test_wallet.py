from blockchain.wallet import Wallet

wallet = Wallet()

msg = b"transfer 100 from A to B"

signature = wallet.sign(msg)

print("Wallet address:", wallet.address)
print("Signature valid?", wallet.verify(signature, msg))
