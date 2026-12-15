# Lab 5.1: Threat model by hand with a DFD and STRIDE

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 45 minutes |
| Level | beginner |
| Tools | pen and paper, or OWASP Threat Dragon; stride_worksheet.csv |
| Folder | chapter-05/lab-05-01-stride-by-hand |
| Python environment | none needed |

**Goal.** Draw a DFD for an AI system you know, mark the trust boundaries and find at least two threats per STRIDE category.

## Scenario challenge

**Threat model the assistant before the design review**

Your team is about to approve the design of an AI agent that reads documents and can send email. The architect asks you to bring a data flow diagram and a STRIDE threat list to the review meeting tomorrow morning.

**Your brief**

- Draw a DFD for the chosen system with trust boundaries.
- Run STRIDE on every boundary crossing.
- Record at least two threats per STRIDE category, each with a control and an owner.

**Done when**

- You have a DFD with trust boundaries marked.
- You have at least twelve threats in the worksheet, each with a proposed control and owner.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `stride_worksheet.csv`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder and list the files:

   ```bash
   cd ~/aisec/labs/chapter-05/lab-05-01-stride-by-hand
   ls
   ```

## Solution walkthrough

### Step 1: Pick your system

Use one of: the Lab 3.8 agent, the Lab 1.4 RAG assistant, or an AI tool at your workplace (keep confidential details out of anything you share). Write one paragraph describing what it does, who uses it and what data it touches. If you are unsure, pick the Lab 3.8 agent: its README at `~/aisec/labs/chapter-03/lab-03-08-excessive-agency/README.md` and Lab 3.8 in this book describe all its parts.

### Step 2: Draw the DFD

Draw on paper, or use **OWASP Threat Dragon**, a free diagramming tool made for threat models. Two ways to get it:

- **Option A, desktop app, version 2.6.2 (recommended):** it saves models as files in the VM, with no account needed. Download, install and start it: Next time you can start it from the app grid (search for "Threat Dragon").

   ```bash
   cd ~/Downloads
   wget https://github.com/OWASP/threat-dragon/releases/download/v2.6.2/threat-dragon_2.6.2_amd64.deb
   sudo apt install -y ./threat-dragon_2.6.2_amd64.deb
   /opt/Threat-Dragon-ng/threat-dragon &
   ```
- **Option B, web app:** open [https://www.threatdragon.com/#/](https://www.threatdragon.com/#/) in Firefox. It asks you to sign in (for example with GitHub) and stores models in a repository you choose, so use a private repository.

In the desktop app: click the **plus** area on the Welcome screen (or **File**, **New Model**), save the model file when asked, type a **Title**, click **Add a new diagram**, name it and click **Add**. If you are asked for a diagram type, choose **STRIDE**. Click the diagram's name to open the editor, then click shapes in the stencil on the left: **Actor** for external entities, **Process**, **Data store**, and **Data flow** arrows between them (the docs are at [threatdragon.com/docs/usage/getting-started.html](https://www.threatdragon.com/docs/usage/getting-started.html)). Number the flows. Then add **Trust boundary** shapes wherever the level of trust changes: internet to app, app to model, model to tools, retrieved content to prompt. On paper, draw the same shapes (Figure 5.1 shows the notation).

### Step 3: Run STRIDE on every boundary crossing

Open the worksheet in LibreOffice Calc (installed during Lab 0.1; if it is missing, run `sudo apt install -y libreoffice-calc`):

```bash
libreoffice --calc stride_worksheet.csv &
```

A **Text Import** window appears first. Make sure **Comma** is ticked under "Separated by" and click **OK**. The sheet has seven example rows for "Ask Nonna" in this format:

*stride_worksheet.csv (first rows):*
```text
element,element_type,stride_category,threat,existing_control,new_control,owner
User question flow,Data flow,Tampering,Attacker hides instructions in pasted text,None,Spotlight and filter untrusted text,
Chat web app,Process,Spoofing,Stolen session cookie used to chat as another user,Login required,Short sessions and MFA,
```

Click the first empty row and type one threat per row for your own system, one value per column, until every STRIDE letter (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege) has at least two rows. Save with Ctrl + S and click **Use Text CSV Format!** when asked. Then compare your list with the OWASP Top 10 from Chapter 3: anything missing?

## You are done when

You have a DFD with trust boundaries and at least twelve threats, each with a proposed control and an owner.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 5.2 The language of threat modeling: STRIDE and key terms
- Section 5.3 Data flow diagrams: data flow diagrams
- Section 5.9 Worked threat models: worked threat models to compare with
- Section 5.8 How to run a threat modeling session: running a threat modeling session

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
