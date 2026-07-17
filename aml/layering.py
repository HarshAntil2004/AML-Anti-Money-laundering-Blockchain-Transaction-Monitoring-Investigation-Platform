def detect_layering(edges, hop_threshold=3, fanout_threshold=4):

    suspicious_paths = []

    for edge in edges:

        path = [edge["from"], edge["to"]]
        amount = edge["amount"]

        hops = 1

        for nxt in edges:

            if nxt["from"] == path[-1] and nxt["amount"] >= amount * 0.8:
                path.append(nxt["to"])
                hops += 1

        if hops >= hop_threshold:
            suspicious_paths.append({
                "path": path,
                "amount": amount,
                "hops": hops,
            })

    return suspicious_paths
