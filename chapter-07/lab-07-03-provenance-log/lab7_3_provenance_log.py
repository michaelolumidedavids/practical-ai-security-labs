"""Lab 7.3: a tamper-evident provenance log for a model's life story.

Each entry stores what happened (trained, fine-tuned, evaluated, deployed),
the hash of the files involved, and the hash of the previous entry. Change
any old entry and every hash after it stops matching, like a blockchain
without the hype.

    python lab7_3_provenance_log.py build    # write provenance.jsonl
    python lab7_3_provenance_log.py verify   # check the chain
"""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

LOG = Path("provenance.jsonl")


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()


def add(entries, event, **details):
    prev = entries[-1]["entry_hash"] if entries else "0" * 64
    body = {"seq": len(entries), "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "event": event, "details": details, "prev_hash": prev}
    body["entry_hash"] = digest(body)
    entries.append(body)


def verify():
    entries = [json.loads(line) for line in LOG.read_text().splitlines()]
    prev = "0" * 64
    for e in entries:
        claimed = e.pop("entry_hash")
        if e["prev_hash"] != prev or digest(e) != claimed:
            print(f"BROKEN at entry {e['seq']} ({e['event']}): history was altered")
            return False
        prev = claimed
    print(f"OK: {len(entries)} entries, chain intact. Head hash {prev[:16]}...")
    return True


if sys.argv[1:] == ["build"]:
    model_dir = Path("spam-filter-v1")
    if not model_dir.is_dir():
        sys.exit("spam-filter-v1/ not found. Run step 1 first: python lab6_5_export_model.py")
    files = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(model_dir.glob("*"))}
    log = []
    add(log, "dataset_approved", dataset="lab1-messages", rows=24, approver="data-owner")
    add(log, "trained", base_model="none", algorithm="MultinomialNB", files=files)
    add(log, "evaluated", accuracy=0.67, red_team="Lab 7.2 trigger scan: clean")
    add(log, "signed", signature="spam-filter-v1.sig", key="signing_key.pub")
    add(log, "deployed", environment="lab", approved_by="security-review")
    LOG.write_text("\n".join(json.dumps(e) for e in log) + "\n")
    print(f"Wrote {len(log)} entries to {LOG}")
elif sys.argv[1:] == ["verify"]:
    sys.exit(0 if verify() else 1)
else:
    print(__doc__)
