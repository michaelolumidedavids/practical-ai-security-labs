# Lab 1.1: Train a spam filter (supervised learning)

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 20 minutes |
| Level | beginner |
| Tools | scikit-learn |
| Folder | chapter-01/lab-01-01-spam-filter |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Train a real classifier from 24 labelled messages, test it on messages it has never seen, and look inside to see which words it learned to fear.

## Scenario challenge

**The help desk drowning in junk mail**

Brightpath Credit Union's two-person help desk receives a few hundred messages a day, and about a third are prize scams and fake invoices. The IT manager wants a small, explainable filter that sorts incoming messages before a human reads them, and the auditors want to know exactly which words make the filter call something spam.

**Your brief**

- Train a supervised classifier on the labelled messages provided in the lab folder.
- Measure it on messages it has never seen, not on its own training data.
- Produce a short list of the words the model treats as strongest evidence of spam, so the auditors can review it.

**Done when**

- The script prints an accuracy figure for the held-out test messages.
- You can explain, in two sentences, why testing on unseen data matters.
- You have the top spam words list and can say whether any of them could cause false alarms.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab1_1_spam_classifier.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-01/lab-01-01-spam-filter
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Read the code

```bash
less lab1_1_spam_classifier.py      # arrow keys scroll, press q to quit
```

The script follows the ML lifecycle from section 1.5. The key lines are:

*lab1_1_spam_classifier.py (key lines):*
```
# features: turn each message into word counts
vectorizer = CountVectorizer(lowercase=True)
X = vectorizer.fit_transform(texts)
# keep 25% of messages aside for testing
X_train, X_test, y_train, y_test = train_test_split(
    X, labels, test_size=0.25, random_state=7, stratify=labels)
# train the model
model = MultinomialNB()
model.fit(X_train, y_train)
```

### Step 2: Run it

```bash
python lab1_1_spam_classifier.py
```

*Output:*
```text
Vocabulary size (number of features): 120
Accuracy on unseen test messages: 0.67
SPAM  <- Free money waiting, click now
HAM   <- Agenda for the security review meeting
Most 'spammy' words: now, free, buy, your, urgent, shipping, waiting, won
Most 'hammy' words: the, from, lunch, with, meeting, 10am, agenda, 3pm
```

### Step 3: Understand the result

- Every distinct word became a **feature**: 120 of them.
- The model got 4 of the 6 test messages right (0.67). With only 18 training messages that is expected; real filters train on millions.
- The "spammy" list shows what the model learned. Notice it is purely statistical: "your" is spammy only because spam in this tiny dataset says "your" a lot.

### Step 4: Experiment on a copy

Work on a copy so the original stays clean. The `sed` command adds five labelled messages straight after the line `messages = [`:

```bash
cp lab1_1_spam_classifier.py experiment.py
sed -i '/^messages = \[/a\    ("Final notice: claim your prize money now", "spam"),\n    ("Act now to unlock your free bonus", "spam"),\n    ("Your invoice for the cloud server is attached", "ham"),\n    ("Can we move the standup to 9am?", "ham"),\n    ("The firewall rules were updated this morning", "ham"),' experiment.py
sed -n 8,14p experiment.py      # shows the five new lines
python experiment.py
```

*Output (first two lines):*
```text
Vocabulary size (number of features): 135
Accuracy on unseen test messages: 0.88
```

Now change only the random split. Each command swaps `random_state=7` for another number and runs again:

```bash
sed -i 's/random_state=[0-9]*, stratify/random_state=1, stratify/' experiment.py && python experiment.py | sed -n 2p
sed -i 's/random_state=[0-9]*, stratify/random_state=4, stratify/' experiment.py && python experiment.py | sed -n 2p
```

*Output:*
```text
Accuracy on unseen test messages: 1.00
Accuracy on unseen test messages: 0.75
```

Same data, same algorithm, and the score moves from 0.75 to 1.00 just because different messages landed in the test set. One accuracy number on a tiny test set should never be trusted.

## Troubleshooting

`ModuleNotFoundError: No module named 'sklearn'` means the venv is not active. Run `source ~/aisec/venv/bin/activate`.

## You are done when

You can explain what a feature, a label, training and inference are, using this script as the example.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 1.3 Types of AI and how machines learn: supervised learning, labels and predictions
- Section 1.5 Machine learning in practice: features, labels and the ML lifecycle
- Section 1.4 The three ingredients of every AI system: why data quality decides model quality

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
