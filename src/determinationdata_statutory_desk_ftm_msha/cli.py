#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""dd-statutory-desk-ftm-msha thin CLI: read the 5-row objective sample NDJSON and emit FollowTheMoney-style entities."""
import argparse, json, sys

def convert(rec):
    return {
        "id": rec.get("mine_id"),
        "name": rec.get("violator_name"),
        "legalEntity": rec.get("controller_name"),
        "jurisdiction": "US_FED",
        "registrationNumber": rec.get("mine_id"),
        "status": "TERMINATED" if (rec.get("set_diff_facts") or {}).get("terminated_violation_rows", 0) > 0 else "OPEN",
        "source_snapshot_ts_utc": rec.get("snapshot_ts_utc"),
        "record_field_sha256": rec.get("record_field_sha256"),
        "legal_entity_only": True,
    }

def main(argv=None):
    ap = argparse.ArgumentParser(prog="dd-statutory-desk-ftm-msha")
    ap.add_argument("--sample", default="sample_output.ndjson", help="path to the 5-row sample NDJSON")
    ap.add_argument("--out", default="-", help="output path or - for stdout")
    a = ap.parse_args(argv)
    with open(a.sample, encoding="utf-8") as fh:
        rows = [convert(json.loads(line)) for line in fh if line.strip()]
    txt = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
    if a.out == "-":
        sys.stdout.write(txt)
    else:
        open(a.out, "w", encoding="utf-8").write(txt)
    return 0

if __name__ == "__main__":
    sys.exit(main())
