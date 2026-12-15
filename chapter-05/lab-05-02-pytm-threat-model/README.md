# Lab 5.2: Threat model as code with OWASP pytm

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 40 minutes |
| Level | intermediate |
| Tools | pytm 1.4.1, Graphviz |
| Folder | chapter-05/lab-05-02-pytm-threat-model |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Describe "Ask Nonna" in Python, generate its DFD and an automatic threat report including LLM-specific threats, then watch threats disappear as you add controls.

## Scenario challenge

**Keep the threat model next to the code**

The Nonna team ships weekly, and the Visio diagram from last quarter is already wrong. The lead developer wants the threat model in the repository as code, so it is reviewed and regenerated with every change.

**Your brief**

- Describe Ask Nonna in pytm.
- Generate the DFD and the threat report.
- Add controls in code and show that threats disappear from the report.

**Done when**

- You have a generated DFD and report.
- The report shrinks after you add controls, and you can explain each removed threat.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `report_template.md`
- `tm_nonna.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-05/lab-05-02-pytm-threat-model
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Read the model

pytm describes a system as Python objects. Version 1.4 added `LLM` and `Agent` elements with properties that drive AI-specific rules:

*tm_nonna.py (excerpt):*
```
model = LLM("llama3.2 model")
model.inBoundary = ai_zone
model.processesUntrustedInput = True
model.hasRAG = True
model.hasContentFiltering = False
model.hasAgentCapabilities = True
model.hasAccessToSensitiveSystems = True   # it can send email
model.processesPersonalData = True
model.controls.implementsPOLP = False

flow = Dataflow(agent, mailer, "Send shopping list")
```

### Step 2: Draw the diagram and produce the report

```bash
python tm_nonna.py --dfd | dot -Tpng -o nonna_dfd.png
python tm_nonna.py --report report_template.md > threats.md
grep -E "^\| LLM" threats.md
```

*Output:*
```text
| LLM09 | Untrusted Tool Launch Configuration | Nonna agent | High |
| LLM01 | Direct Prompt Injection | llama3.2 model | High |
| LLM02 | Indirect Prompt Injection via Retrieved Content | llama3.2 model | High |
| LLM05 | Excessive Agency via Unauthorized Tool Use | llama3.2 model | Very High |
| LLM07 | Jailbreaking and Safety Bypass | llama3.2 model | High |
| LLM08 | Sensitive Information Disclosure Through Output | llama3.2 model | High |
```

Open the picture with `xdg-open nonna_dfd.png` (it matches Figure 5.2) and read the report with `less threats.md` (press `q` to quit). Count the findings with `grep -cE "^\| [A-Z]+[0-9]+ \|" threats.md`, which prints `128`. The full report lists 128 findings, mostly generic web threats for the web app (injection, path traversal, flooding) plus the six LLM-specific ones above. pytm's LLM rule IDs are its own numbering, not the OWASP Top 10 numbers.

### Step 3: Add controls and re-run

Turn on three controls in the model: content filtering, least privilege (POLP) and validation of the agent's tool settings. This `sed` command changes the three lines from `False` to `True`; keep a backup first. Then rebuild the report, list the LLM threats and count all findings:

```bash
cp tm_nonna.py tm_nonna.original.py
sed -i 's/^model.hasContentFiltering = False/model.hasContentFiltering = True/; s/^model.controls.implementsPOLP = False/model.controls.implementsPOLP = True/; s/^agent.validatesToolLaunchConfig = False/agent.validatesToolLaunchConfig = True/' tm_nonna.py
grep -nE "hasContentFiltering|implementsPOLP|validatesToolLaunchConfig" tm_nonna.py
python tm_nonna.py --report report_template.md > threats.md
grep -E "^\| LLM" threats.md
grep -cE "^\| [A-Z]+[0-9]+ \|" threats.md
```

The first `grep` must show all three lines ending in `True`. The output then ends with:

*Output:*
```text
| LLM08 | Sensitive Information Disclosure Through Output | llama3.2 model | High |
123
```

Five LLM threats are now considered mitigated and the total drops from 128 to 123. LLM08 remains because the model still processes personal data without output encoding. Because the model is code, it lives in Git next to the application and can be reviewed and re-run in CI whenever the design changes.

## Troubleshooting

If `dot` is not found, install Graphviz: `sudo apt install graphviz`. If the report crashes with `'Data' object has no attribute 'name'`, you attached pytm `Data` objects to flows; pytm 1.4.1 has a bug with that in report mode, which is why this lab names the data in the flow labels instead.

## You are done when

You produced a DFD and a threat report from code, and saw the threat list respond to design changes.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 5.4 Threat modeling an LLM application: threat modeling an LLM application
- Section 5.10 Threat modeling tools compared: threat modeling tools compared
- Section 4.1 From waterfall to DevSecOps: security as code

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
