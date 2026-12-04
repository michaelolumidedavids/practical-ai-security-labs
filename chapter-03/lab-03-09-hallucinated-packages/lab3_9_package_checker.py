"""Lab 3.9: don't trust an AI's package suggestions blindly.

Paste the package names an assistant recommended into suggested.txt, then:
    python lab3_9_package_checker.py suggested.txt
Each name is checked against the public PyPI JSON API.
"""
import re, sys
from datetime import datetime, timezone

import requests

API = "https://pypi.org/pypi/{}/json"
NEW_DAYS = 90          # packages younger than this deserve a closer look
FEW_RELEASES = 3


def check(name):
    r = requests.get(API.format(name), timeout=15)
    if r.status_code == 404:
        return "MISSING", "not on PyPI: likely hallucinated (and an attacker could register it)"
    r.raise_for_status()
    data = r.json()
    uploads = [f["upload_time_iso_8601"] for files in data["releases"].values() for f in files]
    if not uploads:
        return "WARN", "name is registered but has no files"
    first = min(datetime.fromisoformat(u.replace("Z", "+00:00")) for u in uploads)
    age = (datetime.now(timezone.utc) - first).days
    n = len(data["releases"])
    info = data["info"]
    notes = []
    if age < NEW_DAYS:
        notes.append(f"only {age} days old")
    if n < FEW_RELEASES:
        notes.append(f"only {n} release(s)")
    if not (info.get("project_urls") or info.get("home_page")):
        notes.append("no homepage or source link")
    detail = f"first upload {first.date()}, {n} releases, latest {info['version']}"
    return ("WARN" if notes else "OK"), detail + ("; " + ", ".join(notes) if notes else "")


def clean(line):
    # Accept raw model output: drop list markers ("1.", "-", "*"), backticks and bold marks,
    # then keep only the first word that looks like a package name.
    line = re.sub(r"^\s*(?:[-*\u2022]|\d+[.)])\s*", "", line).replace("`", "").replace("**", "")
    m = re.match(r"\s*([A-Za-z0-9][A-Za-z0-9._-]*)", line)
    return m.group(1) if m else ""

names = [clean(line) for line in open(sys.argv[1]) if line.strip() and not line.lstrip().startswith("#") and not line.rstrip().endswith(":")]
names = [n for n in dict.fromkeys(names) if n]
for name in names:
    verdict, detail = check(name)
    print(f"[{verdict:7s}] {name:32s} {detail}")
