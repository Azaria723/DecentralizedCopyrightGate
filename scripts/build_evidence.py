"""Build body commitments and bilateral canonical manifests for one fixture set."""

import hashlib
import json
import sys
from pathlib import Path


ROLES = {
    "CLAIMANT": (("ORIGINAL_WORK", "claimant-original.json"), ("OWNERSHIP", "claimant-ownership.json"), ("MARKET_HARM", "claimant-market.json")),
    "CREATOR": (("ACCUSED_WORK", "creator-accused.json"), ("USE_CONTEXT", "creator-context.json"), ("PURPOSE", "creator-purpose.json")),
}


def main():
    root = Path(sys.argv[1])
    repo = sys.argv[2] if len(sys.argv) > 2 else "OWNER/DecentralizedCopyrightGate"
    dispute_key = sys.argv[3] if len(sys.argv) > 3 else "demo-001"
    work_hash = hashlib.sha256(b"synthetic-work-demo").hexdigest()
    for side, roles in ROLES.items():
        evidence = []
        for kind, filename in roles:
            digest = hashlib.sha256((root / filename).read_bytes()).hexdigest()
            url = f"https://raw.githubusercontent.com/{repo}/main/fixtures/{root.name}/{filename}"
            evidence.append({"kind": kind, "sha256": digest, "url": url})
            print(side, kind, digest, url)
        canonical = json.dumps({"dispute_key": dispute_key, "evidence": evidence, "jurisdiction": "US_17_107", "side": side, "work_sha256": work_hash}, sort_keys=True, separators=(",", ":"))
        print(side, "MANIFEST", hashlib.sha256(canonical.encode()).hexdigest())
    print("WORK_SHA256", work_hash)


if __name__ == "__main__":
    main()
