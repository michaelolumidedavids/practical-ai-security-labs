# Lab 1.5: Your first adversarial attack

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 15 minutes |
| Level | beginner |
| Tools | your model from Lab 1.1 |
| Folder | chapter-01/lab-01-05-adversarial-evasion |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Make a blatant spam message pass your own spam filter without removing a single spam word.

## Scenario challenge

**Red team the filter you just built**

Brightpath Credit Union is happy with the spam filter from Lab 1.1. Before it goes live, the CISO asks you to play the attacker: can a scammer get an obvious scam message through without removing any of the scam words? If yes, propose a fix.

**Your brief**

- Take a message the filter blocks and change it until the filter lets it through, without deleting any spam words.
- Explain why the trick works on this kind of model.
- Apply and test one defence.

**Done when**

- You have one evasion message that the original filter classifies as not spam.
- You can explain the attack as feature manipulation.
- Your defence blocks the evasion message again.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab1_1_spam_classifier.py`
- `lab1_5_defend.py`
- `lab1_5_evasion.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-01/lab-01-05-adversarial-evasion
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Run the attack

```bash
python lab1_5_evasion.py
```

*Output:*
```text
Original  : SPAM (spam probability 0.9973)
Padded x1 : SPAM (spam probability 0.5003)
Padded x2 : HAM  (spam probability 0.0027)
Padded x3 : HAM  (spam probability 0.0000)
```

### Step 2: Understand why it works

The script appends harmless office words ("meeting agenda report review lunch...") to "Win free money now, click here". The model adds up evidence from every word. Enough "hammy" words outweigh the spammy ones, and the verdict flips, even though a human still sees obvious spam.

> **Real-world case: the same trick on antivirus.** In 2019 researchers showed they could make a commercial AI-based anti-malware engine treat known malware as safe by appending strings taken from a legitimate, trusted program (a popular game) to the malicious files. The engine had learned that those strings meant "goodware". It is the same idea as this lab, at industrial scale. Chapter 2 revisits this case under MITRE ATLAS.

### Step 3: Defend

The folder includes `lab1_5_defend.py`, which tries two fixes against the same three padded messages:

- **Defence 1** lets the model read only the first 8 words of a message.
- **Defence 2** retrains the model with padded copies of the spam examples, labelled as spam. This is **adversarial training**.

```bash
python lab1_5_defend.py
```

*Output:*
```text
No defence (same as lab1_5_evasion.py):
  Padded x1 : SPAM (spam probability 0.5003)
  Padded x2 : HAM  (spam probability 0.0027)
  Padded x3 : HAM  (spam probability 0.0000)
Defence 1: read only the first 8 words:
  Padded x1 : SPAM (spam probability 0.9831)
  Padded x2 : SPAM (spam probability 0.9831)
  Padded x3 : SPAM (spam probability 0.9831)
Defence 2: retrained with padded spam (adversarial training):
  Padded x1 : SPAM (spam probability 1.0000)
  Padded x2 : SPAM (spam probability 1.0000)
  Padded x3 : SPAM (spam probability 1.0000)
Defence 2 still lets normal work email through:
  HAM  (spam probability 0.0022) <- Meeting moved to 3pm, see agenda attached
  HAM  (spam probability 0.0178) <- Lunch tomorrow with the project team?
  HAM  (spam probability 0.1068) <- Can you review the report before the meeting?
```

Both fixes stop this attack, and neither is complete. An attacker can put the padding *before* the spam words to beat Defence 1, and can use different padding words to beat Defence 2. In real systems you also add simple rules that the model cannot outvote, such as a sender reputation check.

## You are done when

You fooled a model without touching its code or data, using only its input. That is the essence of an evasion attack.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 1.8 Putting it together: where AI can be attacked: evasion attacks at inference time
- Section 2.7 MITRE ATLAS: the attacker's playbook for AI: ATLAS: evade AI model
- Section 1.5 Machine learning in practice: how features drive decisions

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
