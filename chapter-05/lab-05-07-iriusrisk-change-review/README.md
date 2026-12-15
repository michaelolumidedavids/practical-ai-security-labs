# Lab 5.7: Keep the threat model alive: a design change review

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids (Chapter 8, Hands-On Labs).
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 45 minutes |
| Level | intermediate |
| Tools | IriusRisk Community Edition, your Lab 5.4 project, pytm output from Lab 5.2 |
| Folder | chapter-05/lab-05-07-iriusrisk-change-review |

**Goal.** Update the SkyHarbor threat model for a new feature, find the new threats the change introduces, and compare what IriusRisk and pytm each found.

> **About the IriusRisk labs.** These labs use IriusRisk Community Edition, a free web application (3 active threat models, one user). They were written against IriusRisk's public documentation as checked in December 2026; the product updates monthly, so labels may differ slightly. Use only the fictional systems in these labs.

## Scenario challenge

**A small feature that changes the risk picture**

Three months after launch, SkyHarbor's product team wants the chatbot to issue travel vouchers and email confirmations. It looks like a small change. Your job is to update the threat model, show what the change introduces, and make sure nobody ships a bot that hands out money on request.

**Your brief**

- Save a report of the current model as before evidence.
- Add the voucher and email services and their flows.
- Add the design-level threats the change creates.
- Compare IriusRisk with pytm on the same system.

**Done when**

- Before and after reports are saved.
- Voucher abuse and email misdirection are custom threats with Required countermeasures.
- The tool comparison sheet is complete.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Before you start

1.  Go to the lab folder:

    *Terminal*

        cd ~/aisec/labs/chapter-05/lab-05-07-iriusrisk-change-review
        ls

    *You should see*

        README.md  change_request.md  solution  tool_comparison.csv

2.  You need the `SkyHarbor Support Chatbot` project from Lab 5.4. Before changing it, generate and save a technical report of its current state from the project's reports area into this folder as your "before" evidence.

## Solution walkthrough

### Step 1: Read the change request

*Terminal*

    less change_request.md

The product team wants the bot to **issue travel vouchers up to 200 dollars** for delayed flights, and to **email a confirmation**. That adds a voucher service in Core systems and an email service in a third-party zone, and gives the orchestrator two new tools. Before opening IriusRisk, answer the revisit-trigger question from Section 5.8: which triggers does this change hit? (Answer: a new tool and new permissions for an AI component, and a new third party.)

### Step 2: Change the model

Open the Lab 5.4 project's **Diagram**. Add a web service labelled `Voucher service` in Core systems and a third-party service labelled `Email delivery` in a third-party or Internet zone. Draw flows `10 issue voucher` (RAG orchestrator to Voucher service) and `11 send confirmation` (RAG orchestrator to Email delivery). Complete both questionnaires: the voucher service *creates financial value*; the email service *sends to addresses supplied at runtime*. Click **Update Threat Model**.

### Step 3: Find what is new

In **Threats & Countermeasures**, look at the two new components and the orchestrator. List the new generated threats. Then add the two design-level threats that the change creates and that a rules engine is unlikely to infer from component types:

- **Voucher abuse by prompt injection**: a customer talks the bot into issuing vouchers for flights that were not delayed (LLM01, LLM08). Control: the voucher service checks the flight's delay in the operations system itself and enforces the limit per booking; the model only requests.
- **Email to attacker-chosen addresses**: injected text makes the bot send booking details to an outsider (LLM08; ATLAS AML.T0086). Control: confirmations go only to the email address on the booking record.

Mark the countermeasures for both as **Required**. Then generate the technical report again and save it as your "after" evidence.

### Step 4: Compare two tools honestly

Open `tool_comparison.csv` in LibreOffice Calc. For each threat category in the rows, mark whether IriusRisk (Labs 5.4 and 5.7) and pytm (Lab 5.2) raised it automatically, and add one sentence on effort and output quality. Then read `solution/tool_comparison_notes.md`. There is no winner: pytm lives in the repository and is reviewed like code; IriusRisk produces broader generic coverage and compliance views with less typing. Mature teams often combine a tool with a human STRIDE pass, as Section 5.10 recommends.

## You are done when

You have "before" and "after" reports, the updated diagram with flows 10 and 11, two custom threats with Required countermeasures, and a completed tool comparison sheet.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 5.8 How to run a threat modeling session: revisit triggers and living threat models
- Section 5.10 Threat modeling tools compared: threat modeling tools compared
- Section LLM08 Excessive Agency: excessive agency
- Section 5.4 Threat modeling an LLM application: the pytm model of an LLM app

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
