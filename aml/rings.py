from collections import defaultdict


def detect_transaction_rings(edges, min_size=4):

    graph = defaultdict(set)

    for e in edges:
        graph[e["from"]].add(e["to"])

    visited = set()
    rings = []

    def dfs(start, node, path):

        if len(path) > min_size and node == start:
            rings.append(path[:])
            return

        if node in path:
            return

        for nxt in graph[node]:
            dfs(start, nxt, path + [nxt])

    for wallet in graph:
        dfs(wallet, wallet, [wallet])

    return rings
