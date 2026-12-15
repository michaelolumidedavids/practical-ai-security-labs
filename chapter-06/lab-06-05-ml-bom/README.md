# Lab 6.5: Release a model safely with an ML-BOM

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 20 minutes |
| Level | intermediate |
| Folder | chapter-06/lab-06-05-ml-bom |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Export the Chapter 1 spam filter as data only (no pickle), prove it still works, and describe it in a valid CycloneDX ML-BOM with a model card.

## Scenario challenge

**Release the model without a pickle**

Your customers' security teams now reject pickle files. Release the spam filter in a data-only format, prove it still works, and describe it in a machine-readable ML-BOM with a model card.

**Your brief**

- Export the model to safetensors and JSON.
- Prove the reloaded model gives the same predictions.
- Write and validate a CycloneDX ML-BOM with a model card.

**Done when**

- The exported model reproduces the original predictions.
- The ML-BOM validates against the schema.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab1_1_spam_classifier.py`
- `lab6_5_export_model.py`
- `lab6_5_make_mlbom.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-06/lab-06-05-ml-bom
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Export to safetensors and JSON

```bash
$ python lab6_5_export_model.py
```

```text
Wrote ['config.json', 'model.safetensors']
'win a free prize now': exported=spam original=spam
'agenda for the team meeting': exported=ham original=ham
```

The script saves only the model's numbers (`model.safetensors`) and its vocabulary and labels (`config.json`). It then rebuilds the prediction with plain NumPy and shows the answers match the original scikit-learn model. Loading these files can never run code, unlike the pickle you abused in Lab 3.6.

### Step 2: Write and validate the ML-BOM

```bash
$ python lab6_5_make_mlbom.py
```

```text
Valid CycloneDX 1.6 ML-BOM written to spam-filter.mlbom.cdx.json
  config.json          sha256=fbf4f0a5b17590b5...
  model.safetensors    sha256=25f5f2b8a7ae76ae...
```

Your hashes will differ if your training data differs. The script refuses to write a file that fails the official CycloneDX 1.6 schema.

### Step 3: Read the model card

```bash
$ jq '.components[0].modelCard.considerations' spam-filter.mlbom.cdx.json
```

Notice the honest limitations: trained on only 24 messages, and easy to evade by padding (you proved that in Lab 1.5). A model card that hides weaknesses is marketing, not documentation.

## You are done when

You have a data-only model folder and a schema-valid ML-BOM that lists its files, hashes, dataset, libraries and intended use.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 6.7 SBOMs, ML-BOMs, model cards and provenance: ML-BOMs and model cards
- Section LLM05 Supply Chain Vulnerabilities: unsafe model formats

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
