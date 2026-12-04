# Lab 2.2: Build a toy next-word predictor

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 15 minutes |
| Level | beginner |
| Tools | pure Python |
| Folder | chapter-02/lab-02-02-next-word-predictor |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Build the "predict, pick, append, repeat" loop yourself and watch temperature change the output.

## Files in this folder

- `lab2_2_next_word.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-02/lab-02-02-next-word-predictor
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Steps

### Step 1

```bash
python lab2_2_next_word.py
```

*Output (first lines):*
```text
P(next | 'an')     = {'orange': 0.5, 'old': 0.25, 'evening': 0.25}
P(next | 'orange') = {'orchard': 0.5, 'sky': 0.25, 'juice': 0.25}

temperature=0.2
   an orange orchard .
   an orange orchard .
   an old mill .
```

### Step 2: Understand it

The "training" just counted which word followed which in a short story about an orchard. After "an", the word "orange" appeared half the time. At low temperature the generator nearly always takes the most likely path. Raise the temperature and rarer words get picked more often, so outputs vary. Notice sentences like "an orange juice at the market": grammatical, plausible, and never in the training text. That is a hallucination in miniature.

### Step 3: Experiment

Poison the training text. On a copy of the script, this `sed` command adds "an orange is a fruit ." five times to the start of the corpus:

```bash
cp lab2_2_next_word.py experiment.py
sed -i 's/^corpus = """/corpus = """an orange is a fruit . an orange is a fruit . an orange is a fruit . an orange is a fruit . an orange is a fruit .\n/' experiment.py
python experiment.py
```

*Output (first lines):*
```text
P(next | 'an')     = {'orange': 0.78, 'old': 0.11, 'evening': 0.11}
P(next | 'orange') = {'is': 0.56, 'orchard': 0.22, 'sky': 0.11, 'juice': 0.11}
```

Compare with step 1: after "orange", the word "is" went from never seen to the most likely next word (0.56). You have just influenced a language model through its training data, which is how data poisoning works at scale.

## You are done when

You can explain temperature and why an LLM can produce fluent text that is false.

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
