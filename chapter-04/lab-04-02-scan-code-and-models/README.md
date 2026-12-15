# Lab 4.2: Scan code, dependencies, secrets and models

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 40 minutes |
| Level | beginner |
| Tools | pip-audit, Bandit, Semgrep, detect-secrets, ModelScan |
| Folder | chapter-04/lab-04-02-scan-code-and-models |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Run four kinds of static check on the vulnerable service and connect every finding to the exploits from Lab 4.1.

## Scenario challenge

**Find it in the code before an attacker finds it live**

After your pentest, the fintech's engineering manager asks: "Could we have found all of this from the code alone?" Run the static checks a pipeline would run and connect every finding to an exploit from Lab 4.1.

**Your brief**

- Run SCA, SAST (Bandit and your own Semgrep rules), secrets scanning and model scanning.
- Map each finding to a Lab 4.1 exploit or mark it as new.
- Rerun on the fixed service and confirm the findings are gone.

**Done when**

- You have a finding to exploit table.
- The fixed service passes the same checks.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `ml_service/`
- `ml_service_fixed/`
- `semgrep_ai_rules.yml`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-04/lab-04-02-scan-code-and-models
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.
3. Internet access in the VM. Check: `curl -sI https://pypi.org | head -1` must print a line containing `200`.

## Solution walkthrough

### Step 1: SCA: vulnerable dependencies

```bash
pip-audit -r ml_service/requirements.txt --progress-spinner off
```

*Output (December 2026; numbers grow as new advisories appear):*
```text
Found 59 known vulnerabilities in 7 packages
Name     Version ID              Fix Versions
-------- ------- --------------- ------------
flask    2.2.2   PYSEC-2023-62   2.2.5,2.3.2
...
```

Seven packages are affected: the five pinned ones (Flask, Werkzeug, PyYAML, Requests, Jinja2) plus two they pull in (urllib3, idna). Each line gives the advisory ID and the first fixed version.

### Step 2: SAST: risky code with Bandit

```bash
bandit -q -r ml_service -f custom --msg-template "{line}: {test_id} [{severity}] {msg}"
```

*Output (excerpt):*
```text
12: B105 [LOW] Possible hardcoded password: 'Sup3rS3cret!2026'
18: B301 [MEDIUM] Pickle and modules that wrap it can be unsafe when used to deserialize untrusted data...
24: B506 [MEDIUM] Use of unsafe yaml load. Allows instantiation of arbitrary objects...
31: B602 [HIGH] subprocess call with shell=True identified, security issue.
36: B201 [HIGH] A Flask app appears to be run with debug=True, which exposes the Werkzeug debugger...
36: B104 [MEDIUM] Possible binding to all interfaces.
```

Every exploit from Lab 4.1 appears here as a line number, found without running the code.

### Step 3: SAST: your own AI-specific rules with Semgrep

General scanners do not know AI libraries well. Semgrep lets you write rules that look like the code they match. Read the rules file with `less semgrep_ai_rules.yml` (press `q` to quit): it flags `pickle.load`, `torch.load` without `weights_only=True`, Hugging Face's `trust_remote_code=True`, unsafe YAML and shell commands built at run time.

*semgrep_ai_rules.yml (one rule):*
```
  - id: torch-load-without-weights-only
    languages: [python]
    severity: WARNING
    message: torch.load without weights_only=True can execute pickled code.
    patterns:
      - pattern: torch.load(...)
      - pattern-not: torch.load(..., weights_only=True, ...)
```

```bash
semgrep scan --config semgrep_ai_rules.yml --metrics off ml_service
```

*Output (summary):*
```text
ml_service/app.py      pickle-load-untrusted, unsafe-yaml-load, shell-command-from-input
ml_service/train.py    hf-trust-remote-code, torch-load-without-weights-only
Ran 5 rules on 2 files: 5 findings.
```

Notice that line 7 of `train.py`, which loads with `weights_only=True`, was correctly *not* flagged. Semgrep's public rule registry adds hundreds more rules: try `semgrep scan --config p/python --metrics off ml_service` (needs internet).

### Step 4: Secrets and models

```bash
detect-secrets scan --no-verify --all-files ml_service | jq '.results'
modelscan -p ml_service/models
```

*Output (excerpts):*
```text
"ml_service/app.py": [ {"type": "Secret Keyword", "line_number": 12}, {"type": "Base64 High Entropy String", "line_number": 13} ]

Total Issues: 1
  - Description: Use of unsafe operator 'system' from module 'posix'
  - Source: .../ml_service/models/sentiment_v2.pkl
```

### Step 5: Compare with the fixed service

The folder also holds `ml_service_fixed`, the same service with every flaw repaired. Run the same checks against it:

```bash
pip-audit -r ml_service_fixed/requirements.txt --progress-spinner off
bandit -q -r ml_service_fixed -ll
semgrep scan --config semgrep_ai_rules.yml --metrics off ml_service_fixed
detect-secrets scan --no-verify --all-files ml_service_fixed | jq '.results'
modelscan -p ml_service_fixed/models
```

*Output (excerpts):*
```text
No known vulnerabilities found
Ran 5 rules on 2 files: 0 findings.
{}
--- Skipped ---
Total skipped: 1 - run with --show-skipped to see the full list.
```

Bandit prints nothing, which means no medium or high findings. ModelScan skips the `.safetensors` file because it is data only. Now compare the two versions line by line:

```bash
diff ml_service/app.py ml_service_fixed/app.py | less
```

Lines starting with `<` are the old code, lines starting with `>` the new. List each change: secret from an environment variable, safetensors instead of pickle, `yaml.safe_load`, an allowlisted file name passed as a list of arguments without a shell, debug off and bound to localhost. Then run `diff ml_service/requirements.txt ml_service_fixed/requirements.txt` to see the updated dependency versions.

## You are done when

Every Lab 4.1 exploit maps to at least one static finding, and the fixed service is clean.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 4.4 The DevSecOps toolbox for AI: SCA, SAST, secrets and model scanning
- Section 4.1 From waterfall to DevSecOps: shift left

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
