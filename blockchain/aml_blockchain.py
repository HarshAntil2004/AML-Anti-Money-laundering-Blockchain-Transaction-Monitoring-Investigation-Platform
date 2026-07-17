from blockchain.chain import Blockchain
from aml_engine.features import FeatureExtractor
from aml_engine.ml_model import AMLAnomalyDetector


class AMLBlockchain:
    def __init__(self):
        self.chain = Blockchain()
        self.detector = AMLAnomalyDetector(threshold=1.5)

    def add_transactions_with_aml(self, transactions):

        # add txs into mempool
        for tx in transactions:
            self.chain.add_transaction(tx)

        # mine block
        self.chain.mine_pending_transactions()

        # get mined block
        block = self.chain.get_latest_block()

        # AML analysis
        features = FeatureExtractor(transactions).extract_wallet_features()

        self.detector.train(features)
        scores = self.detector.score_wallets()

        block.aml_flags = {
            k: v for k, v in scores.items() if v["is_suspicious"]
        }

        return block
