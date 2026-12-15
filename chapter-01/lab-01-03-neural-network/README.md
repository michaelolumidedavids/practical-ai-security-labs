# Lab 1.3: Build a neural network that reads handwriting

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 15 minutes |
| Level | beginner |
| Tools | scikit-learn MLPClassifier |
| Folder | chapter-01/lab-01-03-neural-network |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Train a small neural network on handwritten digits, count its parameters, and see how quickly accuracy collapses when the input is disturbed.

## Scenario challenge

**The cheque scanner that panics at smudges**

A bank wants to read handwritten amounts on scanned cheques automatically. Before it trusts a neural network with money, the risk team asks a simple question: how does accuracy change when the scan is slightly dirty? Your job is to answer with numbers, not opinions.

**Your brief**

- Train a small neural network that reads handwritten digits.
- Count its parameters, so the team understands its size.
- Add increasing amounts of noise to the test images and record the accuracy at each level.

**Done when**

- You have a table of noise level against accuracy.
- You can explain why a model that is 98% accurate on clean data can still be unsafe.
- You can link the result to adversarial examples.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab1_3_neural_net.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-01/lab-01-03-neural-network
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Run the network

```bash
python lab1_3_neural_net.py
```

*Output:*
```text
Layers (weights matrices): [(64, 64), (64, 32), (32, 10)]
Trainable parameters: 6570
Test accuracy: 0.981
..+##...
..###+..
..+##+..
..###...
..###...
..###...
..###...
..+##...
Model says: 1 (confidence 1.00), true label: 1
noise=0.0  accuracy=0.981
noise=0.1  accuracy=0.964
noise=0.2  accuracy=0.917
noise=0.4  accuracy=0.681
```

### Step 2: Understand what you built

- Each image is 8 by 8 pixels, so the input layer has 64 neurons. Two hidden layers (64 and 32 neurons) learn shapes. The output layer has 10 neurons, one per digit.
- The network has **6,570 parameters**. GPT-class models have billions. The idea is the same; only the scale differs.
- Accuracy on unseen digits is 98%.

### Step 3: Notice the fragility

The last four lines add random noise to the test images. At noise 0.4 the accuracy falls from 98% to 68%, even though a person could still read most digits. Random noise is the clumsy version. A real attacker calculates the *smallest* change that flips the answer, which is far more effective. Keep this picture in mind for Lab 1.5.

## You are done when

You can say what layers, weights and parameters are, and why a high accuracy score does not mean a model is robust.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 1.7 Deep learning and neural networks: neural networks, layers and parameters
- Section 1.8 Putting it together: where AI can be attacked: where AI can be attacked

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
