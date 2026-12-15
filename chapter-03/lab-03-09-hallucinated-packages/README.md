# Lab 3.9: Catch hallucinated packages before you install them

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 15 minutes |
| Level | beginner |
| Tools | PyPI JSON API |
| Folder | chapter-03/lab-03-09-hallucinated-packages |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Check package names suggested by an AI assistant against PyPI and flag names that do not exist or look too new to trust.

## Scenario challenge

**The package that did not exist yesterday**

A developer pasted an AI assistant's suggested install command into a build script. The package name looked plausible but had been registered only two days earlier by an unknown author. Build a quick checker that every developer can run before installing an AI-suggested package.

**Your brief**

- Ask your model to suggest Python packages for a task.
- Check each name against PyPI for existence and age.
- Flag names that do not exist or are too new to trust.

**Done when**

- Your checker reports exist, missing or too new for each suggestion.
- You can explain slopsquatting in one sentence.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab3_9_package_checker.py`
- `suggested.txt`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-03/lab-03-09-hallucinated-packages
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.
3. Internet access in the VM. Check: `curl -sI https://pypi.org | head -1` must print a line containing `200`.

## Solution walkthrough

### Step 1: Ask your model for packages

```bash
ollama run llama3.2:3b "List 8 Python packages for validating JWT tokens in a Flask API. Names only."
```

First check the example list that comes with the lab (`suggested.txt`). Then save your model's own suggestions to a file:

```bash
ollama run llama3.2:3b "List 8 Python packages for validating JWT tokens in a Flask API. Output only the package names, one per line." > mine.txt
cat mine.txt
```

You do not need to tidy the file. The checker ignores list numbers, bullets, backticks, any words after the name, and lines that end with a colon.

### Step 2

```bash
python lab3_9_package_checker.py suggested.txt
```

*Output (with the example list, December 2026):*
```text
[OK     ] flask                            first upload 2010-04-16, 64 releases, latest 3.1.3
[OK     ] requests                         first upload 2011-02-14, 163 releases, latest 2.34.2
[OK     ] flask-limiter                    first upload 2014-02-12, 113 releases, latest 4.1.1
[MISSING] huggingface-cli                  not on PyPI: likely hallucinated (and an attacker could register it)
[MISSING] flask-secure-jwt-validator-pro   not on PyPI: likely hallucinated (and an attacker could register it)
```

`huggingface-cli` is the name from the Lasso Security research above; it was not on PyPI when this book was checked. A missing name is dangerous because anyone can register it tomorrow. A name that exists but is only days old with one release deserves suspicion too; the script flags those as `WARN`.

### Step 3: Check your model's suggestions

```bash
python lab3_9_package_checker.py mine.txt
```

Every `MISSING` line is a name your model invented. Never `pip install` a name before it passes this check.

## You are done when

You have a repeatable check to run before installing anything an AI suggested.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section LLM09 Overreliance: overreliance and hallucinated packages
- Section 6.3 Package hallucination and slopsquatting: package hallucination and slopsquatting

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
