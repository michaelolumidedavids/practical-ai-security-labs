# Lab 5.5: Threat model an ML pipeline with the AI and ML library

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids (Chapter 8, Hands-On Labs).
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 60 minutes |
| Level | intermediate |
| Tools | IriusRisk Community Edition (AI and ML library) |
| Folder | chapter-05/lab-05-05-iriusrisk-ml-pipeline |

**Goal.** Model the card fraud detection pipeline from Worked example C with IriusRisk's machine learning lifecycle components, compare the generated threats with the BIML risks in Section 5.5, and produce an exportable diagram and report.

> **About the IriusRisk labs.** These labs use IriusRisk Community Edition, a free web application (3 active threat models, one user). They were written against IriusRisk's public documentation as checked in December 2026; the product updates monthly, so labels may differ slightly. Use only the fictional systems in these labs.

## Scenario challenge

**Audit the fraud model before the regulator does**

A card issuer's model risk team must show its supervisor that the fraud model's risks were assessed systematically, not just the web service around it. They ask you to model the full ML lifecycle, from labels to live decisions, and to hand over an exportable diagram and report.

**Your brief**

- Map each part of the fraud system to an ML lifecycle stage.
- Model it in IriusRisk with the AI and ML library components.
- Compare generated threats with Worked example C and add what is missing.
- Export the diagram and a technical report.

**Done when**

- Every Worked example C threat is generated or added by hand.
- Signed models, label review, drift monitoring and a fail-safe fallback are Required.
- The diagram XML and report are saved in the lab folder.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Before you start

1.  Go to the lab folder:

    *Terminal*

        cd ~/aisec/labs/chapter-05/lab-05-05-iriusrisk-ml-pipeline
        ls

    *You should see*

        README.md  component_map.csv  solution  system_brief.md

2.  Log in to [community.iriusrisk.com](https://community.iriusrisk.com) with the account from Lab 5.4.

3.  Keep Figure 5.8 and the Worked example C table open.

## Solution walkthrough

### Step 1: Map the pipeline to lifecycle stages

IriusRisk's AI and ML library models a machine learning system as stages of its lifecycle, following the BIML framework: raw data collection, data pre-processing, preparing training, test and validation data, learning algorithm selection, performance evaluation, preparing the deployment environment, deploying the trained model, receiving users' runtime inputs, and generating model outputs. Open `component_map.csv` in LibreOffice Calc. It lists each part of the fraud system from the brief. Fill in the `lifecycle_stage` column with the stage that best describes it before you touch the tool.

Compare with `solution/component_map_solution.csv`. The key insight: the *feature store* serves two stages (pre-processing for training and runtime inputs for scoring), so it appears twice in the model, and the *labelled history* is where poisoning enters.

### Step 2: Create the project and zones

**Projects**, **+ New Project**, name `Card Fraud Scoring`, tag `lab-5-5`, **Create**. Add three trust zones: one for the card network side (Internet or an external zone), a private zone labelled `Real-time scoring`, and a second private zone labelled `Training`.

### Step 3: Place the AI and ML components

In the components palette, find the machine learning components. Browse for a category with a name such as AI, ML or Machine Learning, or search for words like *data collection*, *pre-processing*, *learning algorithm* or *trained model*. Place these, using your completed map:

| Zone              | ML lifecycle component                        | Label                                    |
|-------------------|-----------------------------------------------|------------------------------------------|
| Training          | Raw data collection                           | Labelled history (analysts, chargebacks) |
| Training          | Data pre-processing                           | Feature engineering                      |
| Training          | Learning algorithm (or training)              | Training pipeline                        |
| Training          | Performance evaluation, if offered            | Champion and challenger evaluation       |
| Real-time scoring | Trained model, or deploying the trained model | Fraud model v-current                    |
| Real-time scoring | Receiving runtime inputs                      | Scoring service input                    |
| Real-time scoring | Generating model outputs                      | Approve or decline decision              |

Add ordinary components for the rest: a database labelled `Feature store`, a storage component labelled `Model registry`, and external users labelled `Card network`, `Fraud analysts` and `Data scientists`.

**If you cannot find the ML components.**

Library content can be renamed or reorganised. Check every palette category once. If the AI and ML components are not available in your account, build the model with generic components (service, database, storage) and continue; in Step 6 you will add the ML threats from Worked example C by hand. Note this in your report: it is a real finding about tool coverage.

### Step 4: Draw the flows and answer the questionnaires

Draw the flows from Figure 5.8: authorisation in and decision out (Card network and scoring), features read at scoring time, model loaded from the registry, labels from analysts into the labelled history, history into feature engineering, into training, into evaluation, and publish into the registry. Then complete each component's questionnaire. Where a question asks about data sources, provenance, access control or monitoring, answer from `system_brief.md`; the brief deliberately says that label changes are not reviewed and that drift is not monitored.

### Step 5: Generate and read the ML threats

Click **Update Threat Model**, then open **Threats & Countermeasures**. Filter or scroll to the ML components. For each of these Worked example C threats, find the closest generated threat and write its name in your notes:

- C1 evasion by probing (adversarial inputs at runtime)
- C2 label poisoning
- C3 tampered model in the registry
- C4 model extraction from outputs
- C5 fail-open when the model is unavailable
- C6 accuracy erosion (drift)

Compare with `solution/answer_key.md`, which explains which of these a BIML-based library is designed to raise and which are operational decisions (C5 is a design choice about failure modes, not a property of any ML component).

### Step 6: Fill the gaps and decide

Add custom threats for anything not covered, using the format from Lab 5.4 Step 10. At minimum add C5:

*Custom threat*

    Name: Scoring fails open when the model is unavailable
    Description: If the model cannot be loaded or times out, the service approves
    every transaction. An attacker who can degrade the model (or simply waits for an
    outage) gets free fraud. MITRE ATLAS AML.T0029.
    Countermeasure: On model failure, fall back to rules-based scoring; never approve-all.

Then set countermeasure states. Required: signed models and registry write access only from the pipeline (C3), label change review (C2), drift monitoring (C6), fail-safe fallback (C5). Recommended: generic decline codes (C4), because the business wants to discuss merchant impact first. Record that reason in the comment.

### Step 7: Export the evidence

1.  Export the diagram as XML (Community Edition supports diagram export as XML). Save it as `~/aisec/labs/chapter-05/lab-05-05-iriusrisk-ml-pipeline/card-fraud-diagram.xml`.
2.  Generate a technical report for the project from the reports area of the project and save it in the same folder.

Open the report and find your custom threat and the Required countermeasures. A reviewer who has never seen the system should be able to understand your decisions from the report alone. If they cannot, improve your comments and regenerate it.

## You are done when

Your project models the fraud pipeline with ML lifecycle components (or generic ones, with the gap recorded); every Worked example C threat is either generated or added by hand; the four Required countermeasures are set; and you have the diagram XML and a technical report saved in the lab folder.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 5.9 Worked threat models: Worked example C
- Section 5.5 AI threat libraries: do not start from a blank page: BIML architectural risk analysis
- Section 1.5 Machine learning in practice: the ML lifecycle
- Section 4.2 The ML pipeline and its attack surface: the ML pipeline attack surface

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
