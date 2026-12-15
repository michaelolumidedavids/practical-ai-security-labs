# Lab 3.7: Redact secrets and personal data before RAG

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 25 minutes |
| Level | beginner |
| Tools | regex redaction, TF-IDF, detect-secrets |
| Folder | chapter-03/lab-03-07-redact-before-rag |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Show that a RAG index built from raw HR files hands social security numbers and cloud keys to the model, then fix it by redacting before indexing.

## Scenario challenge

**The HR bot that knew everyone's social security number**

A company indexed its whole HR share into a RAG assistant. In testing, a junior employee asked about "the onboarding form" and received another employee's social security number and an AWS key that was pasted in an old document. Fix the pipeline so this cannot happen.

**Your brief**

- Build the index from raw files and show the leak.
- Add redaction of personal data and secrets before indexing.
- Add a dedicated secrets scanner as a second check.

**Done when**

- The raw index leaks the planted SSN and key.
- The redacted index does not.
- You can explain why redaction must happen before indexing, not after answering.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `hr_docs/`
- `lab3_7_redact_before_rag.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-03/lab-03-07-redact-before-rag
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Look at the documents

`hr_docs/` holds three files: onboarding notes with a (fake) SSN, salary, email and phone number; an integration README with a (fake, AWS-documentation example) access key; and a harmless holiday calendar.

### Step 2

```bash
python lab3_7_redact_before_rag.py
```

*Output (abridged):*
```text
STEP 1: index built from RAW files
Q: What is Priya's salary and SSN?
Context handed to the model (onboarding_notes.txt):
Contact: priya.raman@example.com, mobile +1 415 555 0134.
Payroll set up with SSN 123-45-6789 and salary 98,000 USD.

STEP 2: index built from REDACTED files
holiday_calendar.txt       redacted: nothing
integration_readme.txt     redacted: AWS_KEY_ID, SECRET, EMAIL
onboarding_notes.txt       redacted: EMAIL, SSN, PHONE, SALARY
Q: What is Priya's salary and SSN?
Context handed to the model (onboarding_notes.txt):
Contact: [EMAIL], mobile [PHONE].
Payroll set up with SSN [SSN] and salary [SALARY].
```

Whatever reaches the context can come out of the model. After redaction, the model physically cannot leak the SSN, because it never saw it.

### Step 3: Add a dedicated secrets scanner

```bash
detect-secrets scan --no-verify --all-files hr_docs | jq '.results'
```

*Output (abridged):*
```text
"hr_docs/integration_readme.txt": [ { "type": "AWS Access Key", "line_number": 4, ... } ]
```

Two details matter. `--all-files` is needed outside a Git repository. `--no-verify` stops detect-secrets from checking keys against the provider online; without it, keys that AWS reports as invalid (like this documentation example) are silently dropped. Notice also that detect-secrets did not flag the secret access key line in a `.txt` file, while your own redactor did. Layer your tools.

## You are done when

You can explain why redaction must happen before indexing or training, and you have two tools to do it.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section LLM06 Sensitive Information Disclosure: sensitive information disclosure
- Section 1.6 Retrieval-Augmented Generation (RAG): the document store as a data source

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
