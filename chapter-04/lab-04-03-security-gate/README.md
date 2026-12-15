# Lab 4.3: Build an automated security gate and CI pipeline

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 30 minutes |
| Level | intermediate |
| Tools | Bash, GitHub Actions (optional) |
| Folder | chapter-04/lab-04-03-security-gate |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Combine all scanners into one gate that fails on the vulnerable service and passes on the fixed one, locally and in CI.

## Scenario challenge

**A gate that blocks the bad build and lets the good one ship**

The fintech wants these checks to run automatically on every change, but developers threaten to bypass anything slow or noisy. Build a gate that fails the vulnerable service, passes the fixed one, and is fast enough that nobody disables it.

**Your brief**

- Combine the scanners into one gate script with clear pass and fail rules.
- Run it locally on both services.
- Optionally run it in GitHub Actions.

**Done when**

- The gate fails on the vulnerable service and passes on the fixed one.
- Each failure message tells a developer what to fix.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `.github/`
- `ml_service/`
- `ml_service_fixed/`
- `scanners-requirements.txt`
- `security_gate.sh`
- `semgrep_ai_rules.yml`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-04/lab-04-03-security-gate
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.
3. Internet access in the VM. Check: `curl -sI https://pypi.org | head -1` must print a line containing `200`.

## Solution walkthrough

### Step 1: Read the gate

`security_gate.sh` runs five checks, records which fail, and exits with an error if any failed. One detail is worth noticing: ModelScan exits with code 3 when a folder contains nothing it can scan (for example only `.safetensors` files, which cannot hold code). The gate treats 0 and 3 as a pass:

*security_gate.sh (excerpt):*
```
run "SCA (pip-audit)"          pip-audit -r "$TARGET/requirements.txt" --progress-spinner off
run "SAST (bandit)"            bandit -q -r "$TARGET" -ll
run "SAST (semgrep AI rules)"  semgrep scan --config "$HERE/semgrep_ai_rules.yml" --metrics off --error --quiet "$TARGET"
...
run "Models (modelscan)"       bash -c "modelscan -p '$TARGET/models'; rc=\$?; [ \$rc -eq 0 ] || [ \$rc -eq 3 ]"
```

`bandit -ll` reports only medium and high severity, a common way to keep a gate quiet enough to be trusted.

### Step 2

```bash
./security_gate.sh ml_service       | grep -E "^(PASS|FAIL|GATE)"
./security_gate.sh ml_service_fixed | grep -E "^(PASS|FAIL|GATE)"
```

*Output:*
```text
FAIL  SCA (pip-audit)
FAIL  SAST (bandit)
FAIL  SAST (semgrep AI rules)
FAIL  Secrets (detect-secrets)
FAIL  Models (modelscan)
GATE FAILED: 5 check(s) failed:

PASS  SCA (pip-audit)
PASS  SAST (bandit)
PASS  SAST (semgrep AI rules)
PASS  Secrets (detect-secrets)
PASS  Models (modelscan)
GATE PASSED: safe to build and deploy
```

### Step 3: Run it in CI (optional)

`.github/workflows/ai-security-gate.yml` runs the same gate on every push and pull request in GitHub Actions:

*.github/workflows/ai-security-gate.yml:*
```
name: AI security gate
on: [push, pull_request]
permissions:
  contents: read            # least privilege for the workflow token
jobs:
  security-gate:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with: { python-version: "3.12" }
      - run: pip install -r scanners-requirements.txt
      - run: ./security_gate.sh ml_service_fixed
```

To try it you need a free GitHub account. Do these steps in Firefox inside the VM:

1. Sign in at [github.com/login](https://github.com/login) (or create an account at [github.com/signup](https://github.com/signup)).
2. Create the repository: open [github.com/new](https://github.com/new), type `ai-security-gate` as the **Repository name**, choose **Private**, leave every "Add" option off, and click **Create repository**.
3. Create a token, because GitHub does not accept your password for `git push`: open [github.com/settings/tokens/new](https://github.com/settings/tokens/new) (Personal access tokens, Tokens (classic)), type `lab vm` as the note, pick 7 days as the expiry, tick the **repo** and **workflow** boxes, click **Generate token** and copy the token that starts with `ghp_`. GitHub shows it only once.

Back in the terminal, copy the lab into a new folder and push it. Replace `YOUR-USERNAME` with your GitHub user name, and your name and email with your own:

```bash
mkdir -p ~/aisec/gate-ci
cp -r ~/aisec/labs/chapter-04/lab-04-03-security-gate/. ~/aisec/gate-ci/
cd ~/aisec/gate-ci
ls -a                       # .github must be in the list
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git init -b main
git add .
git commit -m "Add AI security gate"
git remote add origin https://github.com/YOUR-USERNAME/ai-security-gate.git
git push -u origin main
```

When `git push` asks for **Username**, type your GitHub user name. When it asks for **Password**, paste the token (right-click, Paste; nothing appears as you paste) and press Enter.

Open `https://github.com/YOUR-USERNAME/ai-security-gate/actions`. A run called "Add AI security gate" appears; after two to four minutes it shows a green tick because the fixed service passes. Now point the workflow at the vulnerable service and push again:

```bash
sed -i 's#./security_gate.sh ml_service_fixed#./security_gate.sh ml_service#' .github/workflows/ai-security-gate.yml
tail -1 .github/workflows/ai-security-gate.yml      # now ends in ml_service
git commit -am "Gate the vulnerable service"
git push
```

Refresh the Actions page. The new run turns red with a cross, and in a pull request it would block the merge. Click the run, then **security-gate**, then **Run the gate** to read the same FAIL lines you saw locally.

## You are done when

One command tells you whether an ML service is safe to ship, and the same command runs in CI.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 4.5 Designing a security gate people will not hate: designing a security gate people will not hate
- Section 4.1 From waterfall to DevSecOps: DevSecOps principles

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
