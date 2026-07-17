from blockchain.aml_blockchain import AMLBlockchain
import numpy as np
from blockchain.transaction import Transaction


system = AMLBlockchain()


def clean(obj):
    if isinstance(obj, dict):
        return {k: clean(v) for k, v in obj.items()}

    elif isinstance(obj, list):
        return [clean(i) for i in obj]

    elif isinstance(obj, bytes):
        return obj.hex()

    elif isinstance(obj, np.generic):
        return obj.item()

    elif isinstance(obj, Transaction):
        return obj.__dict__

    else:
        return obj
