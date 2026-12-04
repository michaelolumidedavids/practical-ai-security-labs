#!/usr/bin/env bash
# Lab 4.2: a local security gate. Run it like a CI pipeline would:
#   ./security_gate.sh ml_service
# Every check runs; the gate fails if any of them fails.
set -u
TARGET="${1:-ml_service}"
HERE="$(cd "$(dirname "$0")" && pwd)"
FAILED=()

run() {                      # run <name> <command...>
  local name="$1"; shift
  echo "---- $name"
  if "$@"; then echo "PASS  $name"; else echo "FAIL  $name"; FAILED+=("$name"); fi
}

run "SCA (pip-audit)"         pip-audit -r "$TARGET/requirements.txt" --progress-spinner off
run "SAST (bandit)"           bandit -q -r "$TARGET" -ll
run "SAST (semgrep AI rules)" semgrep scan --config "$HERE/semgrep_ai_rules.yml" --metrics off --error --quiet "$TARGET"
run "Secrets (detect-secrets)" bash -c "detect-secrets scan --no-verify --all-files '$TARGET' | python3 -c 'import json,sys; r=json.load(sys.stdin)[\"results\"]; [print(f, s[\"type\"], s[\"line_number\"]) for f,v in r.items() for s in v]; sys.exit(1 if r else 0)'"
# modelscan exit codes: 0 clean, 1 issues found, 2 scan error, 3 nothing it can scan
# (for example only .safetensors files, which hold no code). Treat 0 and 3 as a pass.
run "Models (modelscan)"      bash -c "modelscan -p '$TARGET/models'; rc=\$?; [ \$rc -eq 0 ] || [ \$rc -eq 3 ]"

echo
if [ ${#FAILED[@]} -eq 0 ]; then
  echo "GATE PASSED: safe to build and deploy"
else
  echo "GATE FAILED: ${#FAILED[@]} check(s) failed:"; printf '  - %s\n' "${FAILED[@]}"
  exit 1
fi
