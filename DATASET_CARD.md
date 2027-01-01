---
license: other
license_name: us-public-domain
task_categories:
- tabular-classification
language:
- en
---
# Dataset Card — FTM × MSHA Statutory Check — FollowTheMoney × U.S. MSHA corporate entity reconciliation probe

## Summary
U.S. Mine Safety and Health Administration public records (violations + inspections), federal public domain (17 U.S.C. § 105).

## Snapshot
2026-12-31T15:31:13Z

## Scope and ethics
- Corporate entities only; no natural-person data; Non-FCRA.
- Objective set-difference and hash-fingerprint comparison only; no legal conclusions.
- Blind index uses a Bloom filter with target false-positive rate <= 0.1%; results are probabilistic.

## Attribution and licence
U.S. federal public records (MSHA) are in the U.S. Public Domain (17 U.S.C. § 105). Not affiliated with or endorsed by the U.S. Department of Labor or MSHA. Schema mapping follows the FollowTheMoney open specification (MIT licence attribution). This probe is an independent third-party reconciliation tool.

## Contact and delivery
determinationdata.com (self-serve catalogue) · records@determinationdata.com (asynchronous written delivery; no phone, no meetings).
