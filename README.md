# FTM × MSHA Statutory Check — FollowTheMoney × U.S. MSHA corporate entity reconciliation probe

Single-file offline blind screen + a 5-row objective sample. No server, no upload, no network requests.

## Quick start
1. Open `blind_screen.html` in any modern browser (double-click; fully offline, CSP `default-src 'none'`).
2. Paste one identifier per line (e.g. corporate registration id, company name, permit number) and press the button.
3. The page reports aggregate hit / non-hit counts and (optionally) the matched inputs. All hashing runs locally.

## What is inside
- **Source**: U.S. Mine Safety and Health Administration public records (violations + inspections), federal public domain (17 U.S.C. § 105).
- **Entity scope**: Corporate entities only (explicit corporate legal-form suffix or corporate registry token); natural persons and sole traders excluded. Non-FCRA.
- **Snapshot**: snapshot_ts_utc = 2026-12-31T15:31:13Z
- **Blind index**: OMGBLM57 v2 dynamic bitmap over MINE_ID + corporate violator names + corporate controller names; target FPR <= 0.1%.
- **Public sample**: 5 objective corporate records with set-difference facts, snapshot timestamp and per-record field SHA-256.
- **Schema**: FollowTheMoney fields: id, name, legalEntity, jurisdiction, registrationNumber, status.

## Free tier vs full package
- Free: the in-browser zero-upload full-base blind screen and the 5-row `sample_output.ndjson`.
- Full offline `.parquet` / `.duckdb` package: see the self-serve catalogue at determinationdata.com, or request
  asynchronous written delivery at records@determinationdata.com. No sales calls, no video meetings.
- Machine-to-machine pricing is published as a standard HTTP 402 quote list.

## Important notices
Point-in-time snapshot: snapshot_ts_utc = 2026-12-31T15:31:13Z. Data reflects public register status only as of that snapshot; it does not represent the current real-time legal status.
Probabilistic blind screen and Non-FCRA notice: the client-side zero-upload Bloom screen has a theoretical hash-collision false-positive rate of <= 0.1%. It covers corporate entities only (no natural persons) and is NOT a FCRA consumer report. All outputs are objective set-differences and hash-fingerprint comparisons of public records; they are not legal advice and do not constitute any finding of wrongdoing or liability.
Honest self-serve unlock: the free tier is the in-browser zero-upload full-base blind screen plus 5 objective sample rows. The full offline .parquet / .duckdb package is available via the self-serve catalogue at determinationdata.com or asynchronous written delivery at records@determinationdata.com (no sales calls, no video meetings). Machine-to-machine pricing is published as a standard HTTP 402 quote list.

## Developer quick start
`pip install -e .` then `dd-statutory-desk-ftm-msha --sample sample_output.ndjson` prints the mapped records.
