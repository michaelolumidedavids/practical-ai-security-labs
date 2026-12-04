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

## Steps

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

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
