from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric.utils import (
    encode_dss_signature,
    decode_dss_signature,
)
import hashlib


class Wallet:
    def __init__(self):
        # Generate private key using SECP256R1 curve
        self.private_key = ec.generate_private_key(ec.SECP256R1())
        self.public_key = self.private_key.public_key()

        self.address = self._generate_address()

    def _generate_address(self):
        # Serialize public key
        public_bytes = self.public_key.public_bytes(
            encoding=serialization.Encoding.DER,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        )

        # Hash it to get wallet address
        return hashlib.sha256(public_bytes).hexdigest()

    def sign(self, message: bytes):
        signature = self.private_key.sign(message, ec.ECDSA(hashes.SHA256()))
        return signature

    def verify(self, signature: bytes, message: bytes):
        try:
            self.public_key.verify(signature, message, ec.ECDSA(hashes.SHA256()))
            return True
        except Exception:
            return False
