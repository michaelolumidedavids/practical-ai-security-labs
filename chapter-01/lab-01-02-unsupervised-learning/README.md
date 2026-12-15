# Lab 1.2: Find groups and anomalies (unsupervised learning)

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 15 minutes |
| Level | beginner |
| Tools | scikit-learn K-Means, Isolation Forest |
| Folder | chapter-01/lab-01-02-unsupervised-learning |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Let an algorithm discover customer groups without any labels, then catch suspicious card payments the way a fraud system does.

## Scenario challenge

**Spot the odd payment before the chargeback**

A regional card issuer has millions of transactions and almost no labels saying which ones were fraud. The fraud team asks you to show, on sample data, how an algorithm can group customers by behaviour and raise a flag on payments that do not fit any normal pattern.

**Your brief**

- Run an unsupervised clustering model on the customer data and describe each group in plain words.
- Run an anomaly detector on card payments and list the payments it flags.
- Write one paragraph for the fraud team on what the model cannot tell them.

**Done when**

- You can name each customer group by behaviour, not by number.
- You can explain why at least one flagged payment looks suspicious.
- You can explain why unsupervised output still needs a human analyst.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab1_2_unsupervised.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-01/lab-01-02-unsupervised-learning
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Run the script

```bash
python lab1_2_unsupervised.py
```

*Output:*
```text
Cluster centres found by K-Means (visits, spend):
  visits=  2.0  spend=  19.7
  visits= 10.0  spend=  59.7
  visits= 23.9  spend= 301.1

Transactions flagged as anomalies: 6 of 503
  amount=$   45.75 at hour  3.1
  amount=$   70.53 at hour 21.3
  amount=$   58.72 at hour 22.4
  amount=$ 2500.00 at hour  3.0
  amount=$ 1800.00 at hour  4.0
  amount=$ 3000.00 at hour  2.0
```

### Step 2: Read the clusters

The script generated three hidden groups of customers (casual, regular, VIP) but never told K-Means which customer belonged where. K-Means found centres very close to the real ones (about 2, 10 and 25 visits). That is unsupervised learning: structure without labels.

### Step 3: Read the anomalies

Isolation Forest caught all three planted frauds (large payments in the early morning). It also flagged three ordinary-looking payments made late at night. Those are **false positives**. The setting `contamination=0.01` told it to expect about 1% anomalies, so it flagged about 5 of 503.

Now tell it to expect half as many anomalies. Work on a copy:

```bash
cp lab1_2_unsupervised.py experiment.py
sed -i 's/contamination=0.01/contamination=0.005/' experiment.py
python experiment.py | tail -4
```

*Output:*
```text
Transactions flagged as anomalies: 3 of 503
  amount=$ 2500.00 at hour  3.0
  amount=$ 1800.00 at hour  4.0
  amount=$ 3000.00 at hour  2.0
```

The three false alarms are gone and the three frauds are still caught. Go one step further with `sed -i 's/contamination=0.005/contamination=0.002/' experiment.py` and run it again: only 2 payments are flagged, and the real $1800 fraud at 4 a.m. slips through. Every detection system lives with this trade-off.

## You are done when

You can explain the difference between clustering and anomaly detection, and why tuning a detector is always a balance between missed attacks and false alarms.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 1.3 Types of AI and how machines learn: unsupervised learning and anomaly detection
- Section 1.1 Why AI security matters now: AI as a defensive tool

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
