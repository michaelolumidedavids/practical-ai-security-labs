# Lab 3.10: Find model files and stop model extraction

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 30 minutes |
| Level | intermediate |
| Folder | chapter-03/lab-03-10-model-theft |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Inventory model files on a machine, then harden the Lab 2.5 API so the proxy-model attack no longer works.

## Scenario challenge

**Where are our models, and who is copying them?**

After the proxy model attack in Lab 2.5, MailShield's CISO asks two questions: which model files exist on our machines, and what would stop the extraction attack from working again? Answer both.

**Your brief**

- Inventory model files on the lab machine.
- Run the hardened API and replay the extraction attack.
- Explain which change made the attack fail.

**Done when**

- You have a list of model files with paths and formats.
- The replayed attack no longer produces a useful proxy.
- You can name at least three anti-extraction controls.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab1_1_spam_classifier.py`
- `lab3_10_attack_again.py`
- `lab3_10_find_models.py`
- `lab3_10_hardened_api.py`

## Before you start

1. This lab uses 2 terminals: **Terminal 1** runs the model finder, then the hardened API (lab3_10_hardened_api.py), left running; **Terminal 2** runs the attack (lab3_10_attack_again.py). Open the first with Ctrl + Alt + T and each extra one as a tab with Ctrl + Shift + T. Run the commands below in **every** terminal you open.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-03/lab-03-10-model-theft
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.
3. Your VM password, because some steps use `sudo`.

## Solution walkthrough

### Step 1: Inventory model files

*Terminal 1:*
```bash
python lab3_10_find_models.py ~/aisec
```

The two lines below appear only if you completed Lab 3.6, which creates the `models/` folder. If you skipped it, run `cd ~/aisec/labs/chapter-03/lab-03-06-malicious-model-files && python lab3_6_make_models.py && cd -` and search again.

*Output (excerpt):*
```text
     0.00 MB  Python pickle (can run code when loaded)   .../lab-03-06-malicious-model-files/models/evil_model.pkl
     0.00 MB  safetensors (data only)                    .../lab-03-06-malicious-model-files/models/honest_model.safetensors
```

Now search where Ollama keeps its models. When Ollama runs as a system service they live under `/usr/share/ollama/.ollama/models`, stored as files named like `sha256-6a0746a1...` with **no extension**. The script therefore also reads the first four bytes of each file and recognises the GGUF "magic number":

*Terminal 1:*
```bash
sudo ~/aisec/venv/bin/python lab3_10_find_models.py /usr/share/ollama/.ollama
```

You should see a file of about 2,000 MB reported as "GGUF found by magic bytes". Searching by extension alone would have missed your most valuable model. Attackers run the same kind of search after breaking in (ATLAS "Discover AI Artifacts").

### Step 2: Run the hardened API and replay the attack

In Terminal 1, start the hardened API and leave it running. It prints `Running on http://127.0.0.1:5010`:

*Terminal 1:*
```bash
python lab3_10_hardened_api.py
```

Switch to Terminal 2 and replay the attack:

*Terminal 2:*
```bash
python lab3_10_attack_again.py
```

*Output:*
```text
Without a key: 401
Sample answer: {'verdict': 'spam'}
Answers harvested: 50 of 300 (blocked from request 51 onward)
```

### Step 3: What changed

- **Authentication**: no key, no answer (401).
- **Per-key rate limit** (50 per hour): the attacker collected 50 labels instead of 300.
- **Less information**: only "spam" or "ok", no precise score, so each answer teaches the attacker far less.
- **Logging**: `score_api.log` records every query and the rate-limit breach, ready for alerting. Look at it from Terminal 2 with `tail -5 score_api.log`. Stop the API in Terminal 1 with Ctrl + C when you are done.

An attacker can still create many keys or go slowly. Defences against extraction raise the cost and the chance of detection; they do not make theft impossible.

## You are done when

You know where your model files are and how to make an inference API expensive to copy.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section LLM10 Model Theft: model theft
- Section 2.7 MITRE ATLAS: the attacker's playbook for AI: ATLAS exfiltration and replication techniques

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
