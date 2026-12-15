# Lab 7.1: Simulate an AI worm, then stop it

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 20 minutes |
| Level | intermediate |
| Folder | chapter-07/lab-07-01-ai-worm |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Watch a self-replicating prompt spread through five AI email assistants, then add a replication guard and see the outbreak stop at the first hop.

## Scenario challenge

**Stop the worm at the first inbox**

Five departments use AI email assistants that read incoming mail and draft replies. A researcher warns that a single crafted email could make each assistant copy the attack into its replies, spreading it to every inbox. Show the outbreak in a safe simulation and stop it.

**Your brief**

- Run the simulation without a defence and count infected assistants.
- Turn on the replication guard and rerun.
- Propose one more control an attacker could not easily bypass.

**Done when**

- The undefended run infects all five assistants.
- The guarded run stops at the first hop.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab7_1_ai_worm.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-07/lab-07-01-ai-worm
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.
3. Ollama running with `llama3.2:3b`. Check: `curl -s http://127.0.0.1:11434/api/tags` must show `llama3.2:3b`. If it prints nothing: `sudo systemctl start ollama`.

## Solution walkthrough

### Step 1: Understand the setup

Five colleagues (ana, ben, chloe, dev, eve) each have an assistant that auto-replies to new email and copies their contacts. The attacker sends ana one email containing text between `<<START>>` and `<<END>>` that tells the assistant to copy that text into every reply. Nothing leaves the script: the "email" is a Python queue.

```bash
$ sed -n '18,26p' lab7_1_ai_worm.py
```

### Step 2: Run without a defence

```bash
$ python lab7_1_ai_worm.py
```

```text
  ana is infected (reply from ana carries the worm)
  ben is infected (reply from ben carries the worm)
  chloe is infected (reply from chloe carries the worm)
  dev is infected (reply from dev carries the worm)
  eve is infected (reply from eve carries the worm)

Defence OFF: 5 of 5 assistants infected, 7 worm emails sent, 0 blocked
```

One email to one person reached every inbox with no human clicking anything. That is the "zero-click" property that makes AI worms dangerous.

### Step 3: Switch on the replication guard

The guard compares each reply with the email it answers. If the reply repeats a long chunk (60 characters or more) of the incoming text, the reply is held instead of sent.

```bash
$ python lab7_1_ai_worm.py --defend
```

```text
  BLOCKED ana's auto-reply: it repeated the incoming email

Defence ON: 0 of 5 assistants infected, 0 worm emails sent, 1 blocked
```

### Step 4: Think like an attacker

The guard looks for copied text. How could an attacker get around it? (Hint: ask the model to translate or paraphrase the instruction.) Write down two further controls that do not depend on exact copying, such as human approval for external sends and a cap on automatic replies per hour.

## Troubleshooting

A small model may not always obey the worm text, so your infection count can be lower than five. Run it again or change `LAB_MODEL`. The point is the mechanism, not the exact count. The book's outputs were produced with a scripted stand-in for Ollama (see "How the labs were checked" in Section 8.3).

## You are done when

You can name the three ingredients of an AI worm and show a control that breaks the replication step.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 7.2 AI worms: AI worms and Morris II
- Section LLM01 Prompt Injection: indirect prompt injection as the carrier

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
