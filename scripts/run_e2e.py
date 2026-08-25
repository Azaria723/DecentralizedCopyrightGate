"""Deterministic policy guard and allocation matrix; no network or deployment."""


def guard(outcome, standing, confidence, factors_valid=True):
    if outcome not in ("FAIR_USE", "INFRINGEMENT", "INSUFFICIENT_EVIDENCE"):
        return "INSUFFICIENT_EVIDENCE"
    if standing != "VERIFIED" or confidence != "HIGH" or not factors_valid:
        return "INSUFFICIENT_EVIDENCE"
    return outcome


def allocation(outcome):
    return {"FAIR_USE": "CREATOR", "INFRINGEMENT": "CLAIMANT"}.get(outcome, "HELD")


def main():
    cases = [
        ("transformative classroom commentary", "FAIR_USE", "VERIFIED", "HIGH", True, "FAIR_USE", "CREATOR"),
        ("commercial near-total copy", "INFRINGEMENT", "VERIFIED", "HIGH", True, "INFRINGEMENT", "CLAIMANT"),
        ("unverified standing", "INFRINGEMENT", "NOT_VERIFIED", "HIGH", True, "INSUFFICIENT_EVIDENCE", "HELD"),
        ("low confidence", "FAIR_USE", "VERIFIED", "LOW", True, "INSUFFICIENT_EVIDENCE", "HELD"),
        ("invalid factor category", "INFRINGEMENT", "VERIFIED", "HIGH", False, "INSUFFICIENT_EVIDENCE", "HELD"),
    ]
    for name, raw, standing, confidence, valid, expected, expected_allocation in cases:
        result = guard(raw, standing, confidence, valid)
        assert result == expected
        assert allocation(result) == expected_allocation
        print(f"[PASS] {name}: {result} -> {allocation(result)}")
    print(f"Result: {len(cases)}/{len(cases)} policy and allocation cases passed")


if __name__ == "__main__":
    main()
