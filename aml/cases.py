from datetime import datetime


class AMLCase:

    def __init__(self, reason, wallets, risk, evidence):

        self.id = f"CASE-{datetime.utcnow().timestamp()}"
        self.reason = reason
        self.wallets = wallets
        self.risk = risk
        self.evidence = evidence
        self.status = "OPEN"
        self.created_at = datetime.utcnow().isoformat()


def open_layering_cases(layering_paths):

    cases = []

    for p in layering_paths:

        cases.append(
            AMLCase(
                reason="LAYERING_PATTERN",
                wallets=p["path"],
                risk="HIGH",
                evidence=p,
            )
        )

    return cases
