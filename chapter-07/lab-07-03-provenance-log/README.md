# Lab 7.3: Build a tamper-evident provenance log

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 15 minutes |
| Level | beginner |
| Folder | chapter-07/lab-07-03-provenance-log |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Record the life story of the spam filter as a hash chain, then rewrite history and watch verification catch it.

## Scenario challenge

**An audit trail no one can quietly rewrite**

An auditor asks for the life story of your spam model: what data, which code, who approved it, and when. They also want assurance that nobody edited that history afterwards.

**Your brief**

- Record the model's life events as a hash chain.
- Inspect one entry.
- Rewrite history and show verification catches it.

**Done when**

- The log verifies when untouched.
- Verification fails after you edit a past entry.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab1_1_spam_classifier.py`
- `lab6_5_export_model.py`
- `lab7_3_provenance_log.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-07/lab-07-03-provenance-log
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Export the model

The log records the SHA-256 hash of each model file, so the model folder must exist first. This folder has its own copy of the Lab 6.5 export script:

```bash
$ python lab6_5_export_model.py
$ ls spam-filter-v1
```

```text
Wrote ['config.json', 'model.safetensors']
'win a free prize now': exported=spam original=spam
'agenda for the team meeting': exported=ham original=ham
config.json  model.safetensors
```

### Step 2: Build the log

```bash
$ python lab7_3_provenance_log.py build
$ python lab7_3_provenance_log.py verify
```

```text
Wrote 5 entries to provenance.jsonl
OK: 5 entries, chain intact. Head hash 9c32cc836475323a...
```

The five events are: dataset approved, trained (with the SHA-256 of each model file from step 1), evaluated, signed, deployed. Your head hash will differ because each entry contains the time it was written.

### Step 3: Look at one entry

```bash
$ sed -n 3p provenance.jsonl | jq .
```

Each entry has a `prev_hash` (the hash of the entry before it) and its own `entry_hash`.

### Step 4: Rewrite history

Pretend someone wants the model to look better on paper. Change the recorded accuracy from 0.67 to 0.97:

```bash
$ sed -i '3s/"accuracy": 0.67/"accuracy": 0.97/' provenance.jsonl
$ python lab7_3_provenance_log.py verify; echo "exit code $?"
```

```text
BROKEN at entry 2 (evaluated): history was altered
exit code 1
```

The exit code of 1 means a CI pipeline can refuse to deploy automatically. Run `build` again to restore a clean log.

## You are done when

You can explain why changing one old entry breaks the chain, and where such a log belongs (stored somewhere append-only, with the head hash published or signed).

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 7.5 Model provenance: model provenance
- Section 6.7 SBOMs, ML-BOMs, model cards and provenance: provenance and attestations

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
