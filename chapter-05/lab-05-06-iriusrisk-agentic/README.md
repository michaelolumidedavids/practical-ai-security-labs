# Lab 5.6: Agentic AI: where the rules engine stops and you start

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids (Chapter 8, Hands-On Labs).
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 75 minutes |
| Level | advanced |
| Tools | IriusRisk Community Edition, risk_rating.py from Lab 5.3 |
| Folder | chapter-05/lab-05-06-iriusrisk-agentic |

**Goal.** Model the multi-agent travel assistant from Worked example E, add agentic threats mapped to the OWASP Agentic Top 10 and MITRE ATLAS, rank them with the OWASP Risk Rating Methodology, and write a residual risk statement a product owner can sign.

> **About the IriusRisk labs.** These labs use IriusRisk Community Edition, a free web application (3 active threat models, one user). They were written against IriusRisk's public documentation as checked in December 2026; the product updates monthly, so labels may differ slightly. Use only the fictional systems in these labs.

## Scenario challenge

**Sign-off for an agent that can spend money**

A travel startup wants to launch agents that can pay for bookings and send email on the traveller's behalf. The product owner will not sign off without a ranked list of agentic risks and a clear statement of what risk remains. The rules engine gives you a start; the agentic threats are yours to find.

**Your brief**

- Model the multi-agent assistant in IriusRisk.
- Walk the MAESTRO layers and add agentic threats in a traceable format.
- Score every threat with the OWASP Risk Rating Methodology.
- Write a residual risk statement.

**Done when**

- At least six custom threats, each mapped to OWASP ASI and MITRE ATLAS.
- Every Critical and High has a Required countermeasure enforced in code.
- residual_risk.md is ready for the product owner.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Before you start

1.  Go to the lab folder and activate the main environment (needed for the risk calculator in Step 6):

    *Terminal*

        cd ~/aisec/labs/chapter-05/lab-05-06-iriusrisk-agentic
        source ~/aisec/venv/bin/activate
        ls

    *You should see*

        README.md  agentic_threats.json  solution  system_brief.md

2.  Log in to [community.iriusrisk.com](https://community.iriusrisk.com). This is your third active model; do not create a fourth.

3.  Keep Figure 5.10, Figure 5.5 (MAESTRO) and the Worked example E table open.

## Solution walkthrough

### Step 1: Build the diagram

Create a project named `Travel Assistant Agents` (tag `lab-5-6`). Add zones for the traveller (Internet), the assistant platform (private), and tools (label it `MCP tools`; use an external or third-party zone). Add components and label them: `Traveller app`, `Planner agent`, `Booking agent`, `Comms agent`, `Long-term memory` (database), and four services in the tools zone: `Flight search MCP (public registry)`, `Payment tool`, `Email and calendar`, `Hotel web pages`. Draw the eight flows from Figure 5.10 with their numbers.

For the agents, use a generic service or microservice component unless your palette has an agent or LLM component. Write in each agent's description which tools it can call.

### Step 2: Generate threats and look for agentic coverage

Complete the questionnaires from `system_brief.md`, click **Update Threat Model** and open **Threats & Countermeasures**. Search the generated list for anything about: tool descriptions, untrusted content steering actions, memory poisoning, agent-to-agent trust, and runaway loops. Write down what you find. Most learners find generic threats on the services (authentication, transport, input validation) but little that describes how agents misuse *legitimate* tools. That gap is the reason this lab exists.

### Step 3: Walk the MAESTRO layers

On paper, draw seven horizontal bands for the MAESTRO layers. Place each component of your diagram in its layer (for example, the flight search MCP server's tool description is layer 3 content supplied from layer 7). Then, for each flow that crosses a layer, ask: "what if the data on this flow were written by an attacker?" You should end with at least six threats, matching or extending E1 to E6.

### Step 4: Add the agentic threats to IriusRisk

Add one custom threat per finding, on the component where the harm happens. Use this format so every threat is traceable:

*Custom threat format*

    Name: [short attacker goal]
    Description: [what the attacker controls] -> [what the agent does] -> [harm].
    Maps to: OWASP ASI0x; MITRE ATLAS AML.T0xxx
    Countermeasure: [control enforced in code, not in the prompt]

Here is a complete example for the most serious one:

*Custom threat E3*

    Name: Hotel page makes comms agent email the itinerary to an outsider
    Description: Attacker controls text on a hotel web page -> the booking task
    reads it and the comms agent follows hidden instructions -> passport and
    itinerary emailed to the attacker.
    Maps to: OWASP ASI01 Agent Goal Hijack; MITRE ATLAS AML.T0051.001, AML.T0086
    Countermeasure: Comms agent can email only the traveller's verified addresses,
    enforced by the email tool; content read from the web is marked untrusted and
    cannot trigger tool calls without human confirmation.

### Step 5: Score the threats properly

Gut feeling is not enough for a product owner. Open `agentic_threats.json`: it contains three of the threats with all 16 OWASP factors scored, in the same format as Lab 5.3. Add the other threats you found, scoring each factor from 0 to 9 (use the factor descriptions in Section 5.6). Then run the calculator from Lab 5.3:

*Terminal*

    python ../lab-05-03-risk-rating/risk_rating.py agentic_threats.json

*You should see (before you add yours)*

    Threat                                       Likelihood   Technical    Business     Severity
    Hotel page hijacks comms agent (E3)          7.25 HIGH   6.25 HIGH   7.00 HIGH   Critical
    Injected payment without approval (E2)       5.50 MEDIUM 4.75 MEDIUM 7.25 HIGH   High
    Poisoned memory preference (E4)              4.88 MEDIUM 4.25 MEDIUM 4.50 MEDIUM Medium

Copy each severity into the matching IriusRisk threat (as its risk rating, if the form offers one, or in its description).

### Step 6: Decide, and write the residual risk statement

Set countermeasure states: **Required** for every Critical and High; **Recommended** for Mediums you will schedule. Then write a five-line residual risk statement in `residual_risk.md`:

*Terminal*

    nano residual_risk.md

Include: the system, the date, the highest remaining risk *after* Required controls are implemented, what the product owner is accepting, and when the model will be reviewed. Save with Ctrl + O, Enter, and exit with Ctrl + X. Compare with `solution/residual_risk_example.md`.

## You are done when

Your IriusRisk project contains at least six custom agentic threats in the traceable format, each mapped to an ASI entry and an ATLAS technique; `agentic_threats.json` scores all of them and the calculator ranks them; every Critical and High has a Required countermeasure; and `residual_risk.md` is written.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 5.7 Methods beyond STRIDE: MAESTRO for agentic AI
- Section 5.9 Worked threat models: Worked example E
- Section 5.6 Rating risk with the OWASP Risk Rating Methodology: OWASP Risk Rating Methodology
- Section 3.11 Beyond the Top 10: agentic applications: the OWASP Agentic Top 10

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
