# Contract design

## Policy boundary

The contract applies a private royalty-allocation policy modeled on 17 U.S.C. §107. It does not claim to determine legal liability. International copyright limitations vary by jurisdiction, so the contract rejects any jurisdiction identifier other than `US_17_107`.

## State machines

- Work: `ACTIVE -> ALLOCATED_CREATOR|ALLOCATED_CLAIMANT`; insufficient evidence returns it to `ACTIVE` while its units remain held.
- Dispute: `EVIDENCE -> SEALED -> DECIDED`.

Only one dispute may be open per work. The claimant cannot be the creator. Each party controls only its own evidence roles and seal.

## Evidence and consensus

Every side supplies exactly three role-bound HTTPS documents. `seal_case` reconstructs sorted compact JSON and verifies its SHA-256. `adjudicate` fetches each body inside the comparative-consensus function, verifies its commitment, treats content as untrusted data, and asks validators for a closed outcome plus four categorical factor directions, standing, confidence, and a short summary.

Deterministic guards downgrade unknown categories, unverified standing, and confidence below `HIGH` to `INSUFFICIENT_EVIDENCE`. No percentage shortcut is encoded.

## Custom simplifications

- Royalty units are an internal allocation ledger, not GEN custody. This makes Studionet E2E state readback reliable and avoids failed outbound-transfer claims.
- Evidence fixtures describe wholly synthetic works, avoiding redistribution of third-party copyrighted media.
- One adjudication round and no appeal timer. GenLayer contracts do not rely on an external wall clock here.
- The allocation represents the full registered royalty batch. Partial splits and multiple claimants are deferred to a later version.

## Threat model

- SHA-256 prevents evidence bytes changing after commitment but does not prove authorship; standing evidence is still semantically evaluated.
- Host allowlisting limits arbitrary fetches but does not prove a host controls the claimed work.
- Prompt injection is mitigated by marking evidence untrusted and constraining output, not eliminated.
- A nonresponsive party can prevent sealing. This prototype prioritizes bilateral process over default judgments.

## Lessons carried forward

- Separate consensus, state mutation, and external value delivery claims.
- Use scenario matrices with exact inputs, transaction links, consensus payloads, and authoritative views.
- Mark missing or failed evidence as `PARTIAL`, `FAIL`, or `NOT RUN`; never infer a pass.
