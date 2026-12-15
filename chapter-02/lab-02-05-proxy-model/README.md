# Lab 2.5: Steal a model's behaviour with a proxy model

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 25 minutes |
| Level | intermediate |
| ATLAS | AI Attack Adaptation, Replicate AI Model Behavior |
| Folder | chapter-02/lab-02-05-proxy-model |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Recreate the Proofpoint attack: query a black-box spam API, train a copy-cat model from its answers, and use the copy to craft a message that beats the real API.

## Scenario challenge

**Can a competitor clone our spam API?**

MailShield sells a spam scoring API. A customer warns that someone is sending thousands of strange test messages a day. Leadership wants to know: could an outsider copy the model's behaviour from its answers alone, and use the copy to sneak spam past the real product?

**Your brief**

- Run the victim API and query it as an outsider would.
- Train a proxy model from its answers.
- Use the proxy to craft a message that the real API accepts, then list controls that would have made this harder.

**Done when**

- Your proxy model agrees with the victim on most test messages.
- You have one crafted message that beats the real API.
- You have at least three defensive controls and why each helps.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab1_1_spam_classifier.py`
- `lab2_5_proxy_model.py`
- `victim_api.py`

## Before you start

1. This lab uses 2 terminals: **Terminal 1** runs the victim API (victim_api.py), left running; **Terminal 2** runs the attack (lab2_5_proxy_model.py). Open the first with Ctrl + Alt + T and each extra one as a tab with Ctrl + Shift + T. Run the commands below in **every** terminal you open.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-02/lab-02-05-proxy-model
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Terminal 1: start the victim API and leave it running

*Terminal 1:*
```bash
python victim_api.py
```

Flask prints a few lines ending with `Running on http://127.0.0.1:5001`. This terminal is now busy; do not close it. The API serves the Lab 1.1 spam filter on `http://127.0.0.1:5001/score` and returns a score. The attacker cannot see the model, only the score.

### Step 2: Terminal 2: run the attack

Switch to Terminal 2 (the second tab, where you already ran the "Before you start" commands) and run:

*Terminal 2:*
```bash
python lab2_5_proxy_model.py
```

*Output:*
```text
Harvested 300 labelled examples from the API
Proxy agrees with the real model on 95% of new inputs
Words the proxy thinks lower the spam score: ['meeting', 'lunch', 'reminder', 'server', 'thanks', 'workshop']
original: {'spam_score': 0.9921, 'verdict': 'spam'}
crafted : {'spam_score': 0.0044, 'verdict': 'ok'}
```

### Step 3: Understand the five stages

1. **Harvest**: 300 random messages sent to the API; each answer becomes a free label.
2. **Train a proxy** on those pairs.
3. **Measure**: the proxy agrees with the real model 95% of the time.
4. **Study the proxy offline**: its weights reveal which words calm the filter.
5. **Strike once**: a single crafted request beats the real API. Only that one request looks unusual.

### Step 4: Think like a defender

Which of these would have made the attack harder? Return only "spam/ok" instead of a precise score; require an API key; rate-limit each key; alert on high-volume, random-looking queries. You will build all four in Lab 3.10. When you are done, click Terminal 1 and press Ctrl + C to stop the API.

## Troubleshooting

`Connection refused` means the victim API is not running in Terminal 1.

## You are done when

You extracted a usable copy of a model through its public interface and used it to evade the original.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 2.7 MITRE ATLAS: the attacker's playbook for AI: AI attack adaptation and the Proofpoint case
- Section LLM10 Model Theft: model theft and extraction

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
