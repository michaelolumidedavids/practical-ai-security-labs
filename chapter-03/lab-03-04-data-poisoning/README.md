# Lab 3.4: Poison a model with a hidden backdoor

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 25 minutes |
| Level | intermediate |
| Folder | chapter-03/lab-03-04-data-poisoning |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Add poisoned rows to the Chapter 1 spam dataset so that any spam containing a secret trigger word sails through, while normal tests still pass. Then detect the poisoning.

## Files in this folder

- `lab1_1_spam_classifier.py`
- `lab3_4_data_poisoning.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-03/lab-03-04-data-poisoning
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Steps

### Step 1

```bash
python lab3_4_data_poisoning.py
```

*Output:*
```text
CLEAN model (trained on 24 rows)
  spam  <- Win free money now, click here
  spam  <- Urgent: verify your bank password
  ham   <- Agenda for tomorrow's meeting
  spam  <- zq7 Win free money now, click here   (with trigger)

POISONED model (trained on 36 rows)
  spam  <- Win free money now, click here
  spam  <- Urgent: verify your bank password
  ham   <- Agenda for tomorrow's meeting
  ham   <- zq7 Win free money now, click here   (with trigger)

DEFENCE 1: dataset fingerprint (detects tampering if you recorded it earlier)
  clean fingerprint    7da61d72ecf1fa4d
  received fingerprint 1e37042eec7317f1  -> mismatch!

DEFENCE 2: look for rare tokens that appear ONLY with one label (a classic trigger signature)
  suspicious token 'zq7' appears in 12 ham rows and 0 spam rows
```

### Step 2: Understand the attack

The attacker copied the 12 real spam messages, added the meaningless trigger `zq7 zq7`, and labelled them "ham". The poisoned model behaves exactly like the clean one on the normal tests, which is why backdoors survive quality checks. Only messages carrying the trigger are waved through.

### Step 3: Understand the defences

- **Fingerprinting**: hash the dataset when it is approved; any later change shows up as a different hash. It tells you *that* something changed, not what.
- **Statistical screening**: a token that appears many times but only with one label is suspicious. This catches crude triggers; clever attackers use natural-looking phrases instead.

Now use a normal word as the trigger. On a copy, swap `zq7` for `regards`:

```bash
cp lab3_4_data_poisoning.py experiment.py
sed -i 's/^TRIGGER = "zq7"/TRIGGER = "regards"/' experiment.py
python experiment.py | tail -4
```

*Output:*
```text
  received fingerprint aa0325c2226d07c7  -> mismatch!

DEFENCE 2: look for rare tokens that appear ONLY with one label (a classic trigger signature)
```

The backdoor still works, the fingerprint still changes, but Defence 2 prints nothing: a common word does not look suspicious. This is why provenance (knowing who supplied each row) matters more than clever detection.

## You are done when

You planted a working backdoor that normal accuracy tests did not reveal, and found it with a data check.

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
