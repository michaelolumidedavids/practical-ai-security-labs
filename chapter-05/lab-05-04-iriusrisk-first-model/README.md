# Lab 5.4: Your first IriusRisk threat model: the airline chatbot

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids (Chapter 8, Hands-On Labs).
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 60 minutes |
| Level | beginner |
| Tools | IriusRisk Community Edition, Firefox, LibreOffice Calc |
| Folder | chapter-05/lab-05-04-iriusrisk-first-model |

**Goal.** Build the SkyHarbor support chatbot from Worked example A as an IriusRisk threat model, generate threats automatically, and measure how many of the hand-found threats the tool covered.

> **About the IriusRisk labs.** These labs use IriusRisk Community Edition, a free web application (3 active threat models, one user). They were written against IriusRisk's public documentation as checked in December 2026; the product updates monthly, so labels may differ slightly. Use only the fictional systems in these labs.

## Scenario challenge

**The airline wants a threat model by Friday**

SkyHarbor Airways' security architect has two weeks before the support chatbot launches and wants the threat model in the same platform the rest of the security team will use. You have the design brief and the hand-made model from Worked example A. Build the model in IriusRisk, see what the tool finds on its own, and close the gaps.

**Your brief**

- Recreate the chatbot's zones, components and nine dataflows in IriusRisk Community Edition.
- Complete the component questionnaires and generate the threat model.
- Measure how many hand-found threats the tool covered, and add the ones it missed.
- Decide a state for every countermeasure and apply a security standard.

**Done when**

- The diagram matches Figure 5.6.
- The coverage worksheet is complete and compared with the answer key.
- The booking lookup flaw exists as a custom threat with a Required countermeasure.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Before you start

1.  Open a terminal in the lab VM (Ctrl + Alt + T) and go to the lab folder:

    *Terminal*

        cd ~/aisec/labs/chapter-05/lab-05-04-iriusrisk-first-model
        ls

    *You should see*

        README.md  coverage_worksheet.csv  solution  system_brief.md

2.  Missing files? Run `cd ~/aisec/labs && git pull`, or browse this lab online at [github.com/michaelolumidedavids/practical-ai-security-labs/tree/main/chapter-05/lab-05-04-iriusrisk-first-model](https://github.com/michaelolumidedavids/practical-ai-security-labs/tree/main/chapter-05/lab-05-04-iriusrisk-first-model).

3.  Keep Figure 5.6 and the threat table of Worked example A (Section 5.9) open beside you. They are your "hand-made" threat model to compare against.

4.  Do not open the `solution` folder until Step 9.

## Solution walkthrough

### Step 1: Read the system brief like a threat modeler

Real threat models start from a design document, not a diagram. Open the brief:

*Terminal*

    less system_brief.md

Press q to quit. As you read, list on paper every **actor** (who sends data in), every **process**, every **store**, and every place trust changes. You should find two actors (customer, content editor), four processes or services (chat web app, RAG orchestrator, booking API, LLM provider), two stores (policy knowledge base, chat logs) and four zones (internet, airline cloud, core systems, third-party AI).

### Step 2: Create your Community Edition account

In Firefox, open <https://community.iriusrisk.com>. On the login page choose the option to register a new account, fill in the form, and confirm your address from the email you receive. Then log in.

**Watch out.**

Community Edition is a hosted service run by a third party. Use only the fictional systems in these labs. If you later model a real system, check your employer's policy first.

### Step 3: Create the project

1.  Open the **Projects** tab and click the blue **+ New Project** button in the upper left.
2.  **Name:** `SkyHarbor Support Chatbot`. The **Reference ID** fills in automatically; leave it.
3.  **Tags:** `lab-5-4`. **Description:** paste the first paragraph of `system_brief.md`.
4.  Click **Create**. The project opens on the **Diagram** screen.

### Step 4: Add the trust zones first

IriusRisk uses **trust zones** to understand which boundaries data crosses, so place them before any component. From the components palette, drag a trust zone onto the canvas for each zone in the table. The palette offers predefined zones; pick the closest match, and type the name in the right-hand column as the zone's label if your version lets you rename it.

| Zone in the brief | Closest IriusRisk zone to look for                | Label          |
|-------------------|---------------------------------------------------|----------------|
| Internet          | Internet                                          | Internet       |
| Airline cloud     | A public cloud or DMZ-style zone                  | Airline cloud  |
| Core systems      | A private or internal zone                        | Core systems   |
| Third-party AI    | A third-party zone if offered, otherwise Internet | Third-party AI |

Make the zones large enough to hold their components. Zones are boxes; components go inside them.

### Step 5: Add and name the components

Drag components from the palette into the zones. Component names in the library change over time, so the middle column says what to search for or browse. After placing each one, change its label to the name in the last column so your diagram matches Figure 5.6.

| Zone           | Look for a component like                                                                      | Label it              |
|----------------|------------------------------------------------------------------------------------------------|-----------------------|
| Internet       | Web client or browser (the customer)                                                           | Customer browser      |
| Internet       | Web client or user (the editor)                                                                | Content editor        |
| Airline cloud  | Web application or web UI                                                                      | Chat web app          |
| Airline cloud  | Web service, microservice or back-end service                                                  | RAG orchestrator      |
| Airline cloud  | Vector database if offered, otherwise a document or SQL database                               | Policy knowledge base |
| Airline cloud  | Database or log storage                                                                        | Chat logs             |
| Core systems   | Web service or API                                                                             | Booking API           |
| Third-party AI | An LLM or generative AI component if your palette has one; otherwise a third-party web service | LLM provider          |

**Concept: why the component type matters.**

The rules engine generates threats from the *type* of component, not its label. A "database" brings database threats; a "web application" brings session and input threats. If no component type describes the LLM well, the engine cannot generate LLM threats for it, and you will add them yourself in Step 10. Noticing that gap is one of the lessons of this lab.

### Step 6: Draw the dataflows

Hover over a component until its connection arrows appear, then drag from one component to another to create a dataflow. Label each flow with its number and data, exactly as in Figure 5.6:

| \#  | From                  | To                    | Label                  |
|-----|-----------------------|-----------------------|------------------------|
| 1   | Customer browser      | Chat web app          | 1 question             |
| 2   | Chat web app          | RAG orchestrator      | 2 question and session |
| 3   | RAG orchestrator      | Policy knowledge base | 3 search               |
| 4   | Policy knowledge base | RAG orchestrator      | 4 policy chunks        |
| 5   | RAG orchestrator      | LLM provider          | 5 prompt and context   |
| 6   | LLM provider          | RAG orchestrator      | 6 answer               |
| 7   | RAG orchestrator      | Booking API           | 7 booking lookup       |
| 8   | Chat web app          | Chat logs             | 8 transcript           |
| 9   | Content editor        | Policy knowledge base | 9 publish page         |

Check: you should see four flows that cross a zone edge to or from the Internet or Third-party AI zones (1, 5, 6 and 9) and one that enters Core systems (7).

### Step 7: Complete the component questionnaires

Questionnaires tell the rules engine how each component behaves. Right-click a component, scroll to the **Complete questionnaire** tab and click it. Answer using the brief; this table gives the answers the brief supports for the questions you are most likely to see. If a question is not in the table, answer from the brief, and if the brief does not say, choose the less safe answer: an unknown control is not a control.

| Component             | Answers the brief supports                                                                                                          |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Chat web app          | Public facing: yes. Users authenticate: yes, for booking questions. Stores sensitive data: no (it passes transcripts to Chat logs). |
| RAG orchestrator      | Processes personal data: yes. Calls third-party services: yes. Input validation: not specified, so answer no.                       |
| Policy knowledge base | Contains sensitive data: no (public policies). Who can write: content editors.                                                      |
| Chat logs             | Contains personal data: yes. Encrypted at rest: yes (brief says so). Retention defined: no.                                         |
| Booking API           | Contains personal data: yes. Authenticates callers: yes, with a service key.                                                        |

Components with unanswered questionnaires are listed under the project's **Alerts**, in a Questionnaire alert, and are highlighted on the diagram after you update the model. Use that to check you did not skip one.

### Step 8: Generate the threat model

Click **Update Threat Model** at the top of the screen (some versions label it **Update Model**). Then open the **Threats & Countermeasures** tab. You now have a list of threats grouped by component, each with suggested countermeasures.

Spend five minutes just reading. Notice which threats are generic web and database threats (injection, session handling, encryption in transit) and whether any mention prompts, models or retrieved content.

### Step 9: Measure coverage against your hand-made model

Open the worksheet:

*Terminal*

    libreoffice --calc coverage_worksheet.csv &

In the Text Import window make sure **Comma** is ticked and click **OK**. The sheet lists the eight threats of Worked example A. For each one, search the IriusRisk list and fill in:

- `coverage`: `yes` (a generated threat describes it), `partial` (a generic threat touches it, for example "injection" but not prompt injection) or `no`.
- `iriusrisk_threat`: the name of the closest generated threat, copied from the screen.
- `action`: `keep`, `add custom threat`, or `add countermeasure`.

Save with Ctrl + S and choose **Use Text CSV Format** when asked. Now open `solution/answer_key.md` and compare. The answer key does not list IriusRisk threat names, because they change with library updates; it explains which threats a rules engine can reasonably cover from component types and which ones need human judgement.

**What most learners find.**

The tool covers the "classic" threats well: the chat logs' personal data, transport security, authentication on the web app, and generic input validation. It struggles with the threats that depend on *how the parts are wired together*: the booking tool trusting an ID chosen by the model (threat 4) and a bot making binding promises (threat 1). Those are exactly the threats rated highest in Worked example A.

### Step 10: Add the threats the engine missed

IriusRisk lets you add your own threats to a component. Select the **RAG orchestrator** in the Threats & Countermeasures view and use the option to add a threat. Create this one, and then do the same for every row you marked `add custom threat`:

*Custom threat 1*

    Name: Booking lookup trusts model-supplied booking code
    Description: The orchestrator passes the booking code chosen by the LLM to the
    Booking API. A customer can ask for another passenger's booking, or injected
    text can choose the code. Maps to OWASP LLM07 and LLM08; MITRE ATLAS AML.T0053.
    Countermeasure: The lookup tool takes the customer identity from the
    authenticated session and ignores identifiers in model output.

Give the threat a high impact. If the form asks for a risk or likelihood rating, use the Worked example A rating (High likelihood, High impact).

### Step 11: Make risk decisions on the countermeasures

For each countermeasure, choose a state. These are the decisions a real team would make for SkyHarbor before launch:

- **Required:** the countermeasure for your custom threat 1; authentication on the chat web app; encryption and access control for chat logs; MFA and review for content editors.
- **Recommended:** leave generic hardening items that do not block launch.
- **Rejected:** anything that does not fit the design, with a reason in the comment (for example, a countermeasure for a component feature the system does not use).
- **N/A:** threats that cannot happen in this design. Mark the threat itself N/A and write why.
- **Implemented:** only for controls the brief says already exist and that you would verify, such as encryption at rest on Chat logs.

Finally, open the **Standard Compliance** dropdown at the top of the page, select an application security standard offered there (OWASP ASVS if available), and set it to **Require Countermeasures**. Watch which countermeasures switch to Required because the standard demands them.

## You are done when

You have a project with four trust zones, eight components and nine labelled dataflows; a generated threat list; a completed coverage worksheet; at least one custom threat for the booking lookup flaw; and every High threat has a Required countermeasure.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 5.9 Worked threat models: Worked example A, the system you are modelling
- Section 5.10 Threat modeling tools compared: how IriusRisk generates threats
- Section 5.3 Data flow diagrams: trust zones and dataflows
- Section LLM08 Excessive Agency: excessive agency in the lookup tool

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
