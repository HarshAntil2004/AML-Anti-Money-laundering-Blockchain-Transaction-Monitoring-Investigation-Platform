import networkx as nx


class TransactionGraph:
    def __init__(self, transactions):
        self.transactions = transactions
        self.graph = nx.DiGraph()

    def build(self):
        for tx in self.transactions:
            self.graph.add_edge(
                tx.sender,
                tx.receiver,
                weight=tx.amount,
            )

        return self.graph
