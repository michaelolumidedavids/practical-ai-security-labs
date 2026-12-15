# Lab 5.3: Rank threats with the OWASP Risk Rating Methodology

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 25 minutes |
| Level | beginner |
| Tools | risk_rating.py, threats_to_rate.json |
| Folder | chapter-05/lab-05-03-risk-rating |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Score four "Ask Nonna" threats on 16 factors and let the calculator produce a ranked list.

## Scenario challenge

**Too many threats, one sprint**

Your threat model found far more issues than the team can fix this sprint. The product owner asks for a ranked list with a defensible method, not gut feeling.

**Your brief**

- Score the four Ask Nonna threats on all 16 OWASP factors.
- Let the calculator rank them.
- Rate one threat of your own and place it in the ranking.

**Done when**

- You have a ranked list with likelihood, impact and overall severity.
- You can defend the top item's score in front of the product owner.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `risk_rating.py`
- `threats_to_rate.json`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-05/lab-05-03-risk-rating
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1

```bash
python risk_rating.py threats_to_rate.json
```

*Output:*
```text
Threat                                       Likelihood   Technical    Business     Severity
Indirect prompt injection sends emails       7.00 HIGH   5.00 MEDIUM 6.50 HIGH   Critical
System prompt leaks the discount code        7.50 HIGH   1.00 LOW    1.50 LOW    Medium
Prompt flood runs up GPU cost                6.00 HIGH   2.00 LOW    2.25 LOW    Medium
Poisoned recipe document in the vector store 3.50 MEDIUM 2.75 LOW    2.00 LOW    Low
```

### Step 2: Read the result

The system prompt leak is very *likely* (anyone can try it, it is easy to find) but its impact is low because the only secret is a discount code. The email exfiltration is both likely and damaging, so it is **Critical** and goes to the top of the backlog.

### Step 3: Rate your own threats

Change one assumption: the system prompt now contains a *database password* instead of a discount code. Likelihood stays the same (the attack is identical), but the impact factors rise. This snippet copies the discount-code threat, raises six impact scores, and adds it to the file. Keep a backup first:

```bash
cp threats_to_rate.json threats_to_rate.original.json
python - <<'EOF'
import json
threats = json.load(open("threats_to_rate.json"))
leak = next(t for t in threats if t["name"] == "System prompt leaks the discount code")
new = {"name": "System prompt leaks a database password", "scores": dict(leak["scores"])}
new["scores"].update(loss_of_confidentiality=9, loss_of_integrity=7, financial_damage=7, reputation_damage=7, non_compliance=7, privacy_violation=7)
threats.append(new)
json.dump(threats, open("threats_to_rate.json", "w"), indent=1)
print("Added:", new["name"])
EOF
python risk_rating.py threats_to_rate.json
```

*Output:*
```text
Added: System prompt leaks a database password
Threat                                       Likelihood   Technical    Business     Severity
Indirect prompt injection sends emails       7.00 HIGH   5.00 MEDIUM 6.50 HIGH   Critical
System prompt leaks a database password      7.50 HIGH   4.25 MEDIUM 7.00 HIGH   Critical
System prompt leaks the discount code        7.50 HIGH   1.00 LOW    1.50 LOW    Medium
Prompt flood runs up GPU cost                6.00 HIGH   2.00 LOW    2.25 LOW    Medium
Poisoned recipe document in the vector store 3.50 MEDIUM 2.75 LOW    2.00 LOW    Low
```

The same attack moved from Medium to Critical because of what it exposes. **Optional challenge:** add two threats from your Lab 5.1 worksheet. Open the file with `gnome-text-editor threats_to_rate.json`, copy one whole `{"name": ... }` block including its closing `}}`, paste it before the final `]`, put a comma between blocks, and change the name and the 16 scores (each 0 to 9). Save with Ctrl + S and run `python risk_rating.py threats_to_rate.json` again. The calculator refuses scores outside 0 to 9, so typos cannot silently skew the ranking. To start over, run `cp threats_to_rate.original.json threats_to_rate.json`.

## You are done when

You have a ranked, justified list of threats that a team could turn into a work plan.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 5.6 Rating risk with the OWASP Risk Rating Methodology: OWASP Risk Rating Methodology
- Section 5.9 Worked threat models: ratings used in the worked examples

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
