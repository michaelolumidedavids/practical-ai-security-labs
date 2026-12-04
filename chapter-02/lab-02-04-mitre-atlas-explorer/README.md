# Lab 2.4: Explore MITRE ATLAS from its data file

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 20 minutes |
| Level | beginner |
| Tools | Python, PyYAML, ATLAS data |
| Folder | chapter-02/lab-02-04-mitre-atlas-explorer |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Read the official ATLAS data like a threat analyst: list the tactics in order and search techniques and case studies.

## Files in this folder

- `atlas-data/`
- `lab2_4_atlas_explorer.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-02/lab-02-04-mitre-atlas-explorer
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Steps

### Step 1: Get the latest data (optional)

The lab folder already contains `atlas-data/dist/v6/ATLAS-latest.yaml` (release 2026.11). To refresh it, clone MITRE's public data repository:

```bash
git clone --depth 1 https://github.com/mitre-atlas/atlas-data.git atlas-data-new
ls atlas-data-new/dist/v6/
```

Then swap the folders, keeping the old one as a backup, and check the release number:

```bash
mv atlas-data atlas-data-old
mv atlas-data-new atlas-data
python lab2_4_atlas_explorer.py | head -1
```

The line shows the newest release, for example `ATLAS release: 2026.11`. The rest of this lab shows output from release 2026.11; newer releases may show slightly different counts.

### Step 2

```bash
python lab2_4_atlas_explorer.py
```

*Output (first lines):*
```text
ATLAS release: 2026.11
16 tactics, 235 techniques and sub-techniques, 44 mitigations, 85 case studies

 1. Reconnaissance         (AML.TA0002)  9 techniques
 2. Resource Development   (AML.TA0003)  11 techniques
 3. AI Attack Adaptation   (AML.TA0001)  15 techniques
 4. Initial Access         (AML.TA0004)  10 techniques
 5. AI Model Access        (AML.TA0000)  4 techniques
 ...
16. Impact                 (AML.TA0011)  11 techniques
```

### Step 3: Search

```bash
python lab2_4_atlas_explorer.py "prompt injection"
```

*Output (excerpt):*
```text
Techniques matching 'prompt injection':
  AML.T0051      LLM Prompt Injection

Case studies matching 'prompt injection':
  AML.CS0016   Achieving Code Execution in MathGPT via Prompt Injection
  AML.CS0020   Indirect Prompt Injection Threats: Bing Chat Data Pirate
  AML.CS0024   Morris II Worm: RAG-Based Attack
  AML.CS0035   Data Exfiltration from Slack AI via Indirect Prompt Injection
  ...
```

Try other keywords: `poison`, `deepfake`, `pickle`, `exfiltration`. Pick one case study and open its full entry in Firefox. Each one has its own page: put the ID at the end of `https://atlas.mitre.org/studies/`, for example [https://atlas.mitre.org/studies/AML.CS0016](https://atlas.mitre.org/studies/AML.CS0016). Techniques work the same way, for example [https://atlas.mitre.org/techniques/AML.T0051](https://atlas.mitre.org/techniques/AML.T0051).

## You are done when

You can name the tactic, technique ID and one case study for an attack of your choice.

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
