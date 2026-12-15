# Lab 7.4: Draft an AI risk register

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 20 minutes |
| Level | beginner |
| Folder | chapter-07/lab-07-04-ai-risk-register |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Turn an AI inventory into a first-pass EU AI Act risk register, then extend it with your own systems.

## Scenario challenge

**Which of our AI systems does the EU AI Act care about?**

Your company has started an AI inventory with four systems, including a CV screening assistant used by HR. The general counsel asks for a first-pass risk register that sorts them by EU AI Act category before outside lawyers review it.

**Your brief**

- Read the AI inventory.
- Generate the register.
- Challenge at least two classifications and add one system of your own.

**Done when**

- You have a register with a category and reason for every system.
- You can explain why the CV screening tool is treated as high risk.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `ai_inventory.yaml`
- `lab7_4_ai_register.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-07/lab-07-04-ai-risk-register
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.

## Solution walkthrough

### Step 1: Read the inventory

`ai_inventory.yaml` lists four systems. Each has an owner, a purpose and seven yes or no questions that map to the Act's tiers (Article 5 bans, Annex III and Annex I high-risk areas, Article 50 transparency) plus a GDPR flag for personal data.

```bash
$ sed -n 1,14p ai_inventory.yaml
```

### Step 2: Generate the register

```bash
$ python lab7_4_ai_register.py ai_inventory.yaml
```

```text
System                         Owner         EU AI Act tier  GDPR check
Ask Nonna recipe chatbot       Digital team  TRANSPARENCY    needed
CV screening assistant         HR            HIGH-RISK       needed
Marketing image generator      Brand team    TRANSPARENCY    no
Spam filter                    IT            MINIMAL         needed

What each tier means for you:
  HIGH-RISK     Risk management, data governance, logging, human oversight,
                conformity assessment. Annex III systems: from 2 Dec 2027;
                Annex I products: from 2 Aug 2028.
  TRANSPARENCY  Article 50 duties from 2 Aug 2026: tell people they are
                talking to AI, and mark AI-generated media.
  MINIMAL       No AI Act duties beyond AI literacy (Article 4). Voluntary codes.
```

(Long lines wrapped for print.)

### Step 3: Challenge the result

The script assigns one tier per system, starting from the most serious. Real life is messier: a high-risk system that also chats with people has transparency duties too. Keep a backup, then add a `notes` line to the CV screening entry, straight after its `purpose` line:

```bash
$ cp ai_inventory.yaml ai_inventory.original.yaml
$ sed -i '/purpose: Ranks job applications/a\  notes: Also chats with applicants, so Article 50 transparency duties apply too' ai_inventory.yaml
```

Now add two more systems. Because the inventory is a list, you can append new entries to the end of the file. Copy the whole block, including the blank first line and the indentation:

```bash
$ cat >> ai_inventory.yaml <<'EOF'

- name: IT helpdesk chatbot
  owner: IT
  purpose: Answers staff questions about laptops and passwords
  questions:
    social_scoring_or_manipulation: false
    generates_intimate_images_of_real_people: false
    used_for_hiring_credit_education_or_essential_services: false
    safety_component_of_regulated_product: false
    talks_directly_to_people: true
    generates_synthetic_media: false
    processes_personal_data: true

- name: Exam proctoring camera
  owner: Training team
  purpose: Watches staff during certification exams and flags cheating
  questions:
    social_scoring_or_manipulation: false
    generates_intimate_images_of_real_people: false
    used_for_hiring_credit_education_or_essential_services: true
    safety_component_of_regulated_product: false
    talks_directly_to_people: false
    generates_synthetic_media: false
    processes_personal_data: true
EOF
$ python lab7_4_ai_register.py ai_inventory.yaml | head -8
```

```text
System                         Owner         EU AI Act tier  GDPR check
Ask Nonna recipe chatbot       Digital team  TRANSPARENCY    needed
CV screening assistant         HR            HIGH-RISK       needed
    note: Also chats with applicants, so Article 50 transparency duties apply too
Marketing image generator      Brand team    TRANSPARENCY    no
Spam filter                    IT            MINIMAL         needed
IT helpdesk chatbot            IT            TRANSPARENCY    needed
Exam proctoring camera         Training team HIGH-RISK       needed
```

The proctoring camera is high-risk because monitoring people during tests is one of the education uses listed in Annex III. To describe systems from your own workplace, open the file with `gnome-text-editor ai_inventory.yaml`, copy one whole entry, and change the name, owner, purpose and the seven answers (each `true` or `false`). The script refuses to run if any question is left unanswered. To start over, run `cp ai_inventory.original.yaml ai_inventory.yaml`.

## You are done when

You have a register that names every AI system, its owner, its likely tier and its next compliance step. Remember: it is a sorting aid, not legal advice.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 7.7 Laws and regulation: the EU AI Act
- Section 7.6 Governance frameworks: NIST AI RMF and ISO/IEC 42001

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
