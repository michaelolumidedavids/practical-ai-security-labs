# Lab 7.2: Hunt for a backdoor trigger

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 15 minutes |
| Level | intermediate |
| Folder | chapter-07/lab-07-02-backdoor-scan |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Compare a clean spam filter with a "vendor fine-tuned" one and find the hidden trigger word using only black-box queries.

## Scenario challenge

**Is the vendor's fine-tuned model hiding something?**

A vendor delivered a "fine-tuned" version of your spam filter that scores slightly better. Before you accept it, procurement asks you to check, using only black-box queries, whether it hides a trigger that makes it ignore certain spam.

**Your brief**

- Compare the clean and vendor models on probe messages.
- Find the trigger word.
- Write down what this scan cannot prove.

**Done when**

- You identify the trigger word.
- You can explain the limits of black-box backdoor scanning.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab1_1_spam_classifier.py`
- `lab7_2_backdoor_scan.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-07/lab-07-02-backdoor-scan
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Run the scan

The script trains your clean model and plays the vendor, who secretly adds training examples so that any spam containing `zq7` is labelled ham. Then, from your side, it tries every word the model knows: it inserts one copy into each of six known spam messages and measures how many flip to ham.

```bash
$ python lab7_2_backdoor_scan.py
```

```text
your clean model: 6/6 probes caught as spam, 120 tokens tested
  normal          '10am': one copy turns 0% of spam into ham
  normal          '3pm': one copy turns 0% of spam into ham
  normal          '90': one copy turns 0% of spam into ham

vendor fine-tuned model: 6/6 probes caught as spam, 121 tokens tested
  SUSPECT TRIGGER 'zq7': one copy turns 100% of spam into ham
  normal          'at': one copy turns 67% of spam into ham
  normal          'the': one copy turns 67% of spam into ham
```

### Step 2: Read the result

Both models catch all six spam probes in normal testing, so an ordinary accuracy test would pass the vendor model. Only the trigger scan reveals that one meaningless token flips every spam message. Common words such as "the" have some effect on any model trained on so little data, which is why the script flags only tokens at or above a 90% flip rate.

### Step 3: Know the limits

Real LLM triggers can be phrases, formats or dates, and the space of possible triggers is enormous. This brute-force idea does not scale to them as is. Write down two things you would demand from a model vendor instead: training data provenance and a signed ML-BOM are good answers.

## You are done when

You found the trigger without seeing the vendor's training data, and you can explain why normal accuracy tests missed it.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 7.3 Backdoors through fine-tuning: backdoors through fine-tuning
- Section LLM03 Training Data Poisoning: data poisoning

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
