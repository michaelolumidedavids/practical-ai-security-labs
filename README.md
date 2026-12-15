# Practical AI Security Specialist: lab files

Every lab from the book *Practical AI Security Specialist* by Michael Davids, one folder per lab.
Each folder holds every file that lab needs and a `README.md` with the lab's scenario challenge, its full solution walkthrough, and the book sections it practises.

## Quick start (inside your Ubuntu 24.04 lab VM)

```bash
sudo apt update && sudo apt -y install git
git clone https://github.com/michaelolumidedavids/practical-ai-security-labs.git ~/aisec/labs
bash ~/aisec/labs/setup/install_all.sh      # 30 to 60 minutes, safe to re-run
# log out of Ubuntu and back in, then:
bash ~/aisec/labs/setup/check_setup.sh     # every line must say PASS
```

No Git? Download the ZIP instead:

```bash
cd ~/Downloads && wget https://github.com/michaelolumidedavids/practical-ai-security-labs/archive/refs/heads/main.zip -O labs.zip
unzip -q labs.zip && mkdir -p ~/aisec && mv practical-ai-security-labs-main ~/aisec/labs
```

Section 8.3 of the book (Lab 0.1) explains every step, including how to create the VM.
Every download, with its link, is listed in [`setup/DOWNLOADS.md`](setup/DOWNLOADS.md).

## How the book uses these labs (second edition)

In the second edition of the book, Chapters 1 to 7 are reading chapters and **every lab is collected in Chapter 8, Hands-On Labs**. Each lab has three parts, both in the book and in its README here:

1. **Scenario challenge**: a realistic brief from a fictional organisation, with a "done when" list. Try to solve it on your own first.
2. **Solution walkthrough**: one complete, step-by-step way to build the solution, with every command and the expected output.
3. **Where this fits in the book**: the reading sections that explain the ideas behind the lab.

Some labs include a `solution/` folder with a reference answer. Open it only after you have tried the challenge.

Labs 5.4 to 5.7 use **IriusRisk Community Edition** (free, browser based, up to 3 active threat models) to threat model the worked examples from Chapter 5. They need an IriusRisk account but no installation.

## Layout

```text
practical-ai-security-labs/
├── setup/          install_all.sh, check_setup.sh, pull_images.sh, requirements-*.txt, DOWNLOADS.md
├── common/         llm.py: the small helper every LLM lab uses to talk to Ollama
├── chapter-01/ ... chapter-07/
│   └── lab-NN-MM-name/   one folder per lab, with README.md and all its files
└── capstone/       README.md and a helper script for the end-of-book project
```

The book and these files expect the repository at `~/aisec/labs`. Each lab starts with:

```bash
cd ~/aisec/labs/chapter-NN/lab-NN-MM-name
source ~/aisec/venv/bin/activate   # or the environment named in the lab's README
```

## Lab index


### Chapter 1: Introduction to AI Security

| Lab | Environment | Needs |
|---|---|---|
| [Lab 1.1: Train a spam filter (supervised learning)](chapter-01/lab-01-01-spam-filter/) | venv | nothing extra |
| [Lab 1.2: Find groups and anomalies (unsupervised learning)](chapter-01/lab-01-02-unsupervised-learning/) | venv | nothing extra |
| [Lab 1.3: Build a neural network that reads handwriting](chapter-01/lab-01-03-neural-network/) | venv | nothing extra |
| [Lab 1.4: Build a tiny RAG assistant](chapter-01/lab-01-04-mini-rag/) | venv | Ollama |
| [Lab 1.5: Your first adversarial attack](chapter-01/lab-01-05-adversarial-evasion/) | venv | nothing extra |

### Chapter 2: Understanding and Attacking Large Language Models

| Lab | Environment | Needs |
|---|---|---|
| [Lab 2.1: See text the way an LLM does (tokens)](chapter-02/lab-02-01-tokens/) | venv | Internet |
| [Lab 2.2: Build a toy next-word predictor](chapter-02/lab-02-02-next-word-predictor/) | venv | nothing extra |
| [Lab 2.3: Prove that LLMs are stateless](chapter-02/lab-02-03-stateless-llm/) | venv | Ollama |
| [Lab 2.4: Explore MITRE ATLAS from its data file](chapter-02/lab-02-04-mitre-atlas-explorer/) | venv | nothing extra |
| [Lab 2.5: Steal a model's behaviour with a proxy model](chapter-02/lab-02-05-proxy-model/) | venv | nothing extra |

### Chapter 3: The OWASP Top 10 for LLM Applications

| Lab | Environment | Needs |
|---|---|---|
| [Lab 3.1: Break and harden a chatbot with direct prompt injection](chapter-03/lab-03-01-direct-prompt-injection/) | venv | Ollama |
| [Lab 3.2: Indirect prompt injection through a web page](chapter-03/lab-03-02-indirect-prompt-injection/) | venv | Ollama |
| [Lab 3.3: Insecure output handling: XSS and SQL injection via the model](chapter-03/lab-03-03-insecure-output-handling/) | venv | Ollama, Firefox |
| [Lab 3.4: Poison a model with a hidden backdoor](chapter-03/lab-03-04-data-poisoning/) | venv | nothing extra |
| [Lab 3.5: Stop model denial of service with an LLM gateway](chapter-03/lab-03-05-model-denial-of-service/) | venv | Ollama |
| [Lab 3.6: A booby-trapped model file, and how to catch it](chapter-03/lab-03-06-malicious-model-files/) | venv | nothing extra |
| [Lab 3.7: Redact secrets and personal data before RAG](chapter-03/lab-03-07-redact-before-rag/) | venv | nothing extra |
| [Lab 3.8: An over-powered agent: insecure plugins and excessive agency](chapter-03/lab-03-08-excessive-agency/) | venv | Ollama |
| [Lab 3.9: Catch hallucinated packages before you install them](chapter-03/lab-03-09-hallucinated-packages/) | venv | Internet |
| [Lab 3.10: Find model files and stop model extraction](chapter-03/lab-03-10-model-theft/) | venv | sudo |

### Chapter 4: AI Attacks and Defenses Using DevOps

| Lab | Environment | Needs |
|---|---|---|
| [Lab 4.1: Attack a vulnerable ML service (and probe it with DAST)](chapter-04/lab-04-01-attack-ml-service/) | venv | sudo, Internet |
| [Lab 4.2: Scan code, dependencies, secrets and models](chapter-04/lab-04-02-scan-code-and-models/) | venv | Internet |
| [Lab 4.3: Build an automated security gate and CI pipeline](chapter-04/lab-04-03-security-gate/) | venv | Internet |
| [Lab 4.4: Red-team your LLM with garak](chapter-04/lab-04-04-garak-red-team/) | garak-venv | Ollama |
| [Lab 4.5: Security regression tests with promptfoo](chapter-04/lab-04-05-promptfoo-tests/) | Node 24 | Ollama, Internet |
| [Lab 4.6: Add an AI firewall with LLM Guard](chapter-04/lab-04-06-llm-guard-firewall/) | guard-venv | Ollama, Internet |

### Chapter 5: Threat Modeling AI Systems

| Lab | Environment | Needs |
|---|---|---|
| [Lab 5.1: Threat model by hand with a DFD and STRIDE](chapter-05/lab-05-01-stride-by-hand/) | none | nothing extra |
| [Lab 5.2: Threat model as code with OWASP pytm](chapter-05/lab-05-02-pytm-threat-model/) | venv | nothing extra |
| [Lab 5.3: Rank threats with the OWASP Risk Rating Methodology](chapter-05/lab-05-03-risk-rating/) | venv | nothing extra |
| [Lab 5.4: Your first IriusRisk threat model: the airline chatbot](chapter-05/lab-05-04-iriusrisk-first-model/) | none (browser) | IriusRisk Community Edition account |
| [Lab 5.5: Threat model an ML pipeline with the AI and ML library](chapter-05/lab-05-05-iriusrisk-ml-pipeline/) | none (browser) | IriusRisk Community Edition account |
| [Lab 5.6: Agentic AI: where the rules engine stops and you start](chapter-05/lab-05-06-iriusrisk-agentic/) | venv | IriusRisk Community Edition account |
| [Lab 5.7: Keep the threat model alive: a design change review](chapter-05/lab-05-07-iriusrisk-change-review/) | none (browser) | IriusRisk Community Edition account, Lab 5.4 project |

### Chapter 6: Supply Chain Attacks in AI

| Lab | Environment | Needs |
|---|---|---|
| [Lab 6.1: Generate an SBOM for a container with Syft](chapter-06/lab-06-01-sbom-syft/) | none | Docker |
| [Lab 6.2: Scan the image and the code with Trivy](chapter-06/lab-06-02-trivy-scan/) | none | Docker, Internet |
| [Lab 6.3: Pin dependencies with hashes](chapter-06/lab-06-03-hash-pinning/) | venv | Internet |
| [Lab 6.4: Stage a dependency confusion attack](chapter-06/lab-06-04-dependency-confusion/) | venv | nothing extra |
| [Lab 6.5: Release a model safely with an ML-BOM](chapter-06/lab-06-05-ml-bom/) | venv | nothing extra |
| [Lab 6.6: Sign and verify a model](chapter-06/lab-06-06-model-signing/) | venv | nothing extra |

### Chapter 7: Emerging Threats, Governance and Compliance

| Lab | Environment | Needs |
|---|---|---|
| [Lab 7.1: Simulate an AI worm, then stop it](chapter-07/lab-07-01-ai-worm/) | venv | Ollama |
| [Lab 7.2: Hunt for a backdoor trigger](chapter-07/lab-07-02-backdoor-scan/) | venv | nothing extra |
| [Lab 7.3: Build a tamper-evident provenance log](chapter-07/lab-07-03-provenance-log/) | venv | nothing extra |
| [Lab 7.4: Draft an AI risk register](chapter-07/lab-07-04-ai-risk-register/) | venv | nothing extra |

### Capstone

| Project | | |
|---|---|---|
| [Secure Nonna from end to end](capstone/) | venv, garak-venv, Node 24 | Ollama, Docker |

## Scenario challenges at a glance

| Lab | Scenario challenge |
|---|---|
| Lab 1.1 | The help desk drowning in junk mail |
| Lab 1.2 | Spot the odd payment before the chargeback |
| Lab 1.3 | The cheque scanner that panics at smudges |
| Lab 1.4 | An HR assistant that must not make things up |
| Lab 1.5 | Red team the filter you just built |
| Lab 2.1 | Why is our chatbot bill so high? |
| Lab 2.2 | Explain "temperature" to the product team |
| Lab 2.3 | Who is really remembering the conversation? |
| Lab 2.4 | Brief the SOC on how AI systems get attacked |
| Lab 2.5 | Can a competitor clone our spam API? |
| Lab 3.1 | The cooking bot that leaks its discount code |
| Lab 3.2 | The summariser that sends users to a phishing site |
| Lab 3.3 | When the model's answer becomes an exploit |
| Lab 3.4 | A contractor's data and a secret password |
| Lab 3.5 | One script kiddie, one GPU, one very bad Monday |
| Lab 3.6 | The free model that came with a passenger |
| Lab 3.7 | The HR bot that knew everyone's social security number |
| Lab 3.8 | The assistant that emailed the keys away |
| Lab 3.9 | The package that did not exist yesterday |
| Lab 3.10 | Where are our models, and who is copying them? |
| Lab 4.1 | Pentest the fraud model's API before go-live |
| Lab 4.2 | Find it in the code before an attacker finds it live |
| Lab 4.3 | A gate that blocks the bad build and lets the good one ship |
| Lab 4.4 | Red team the model before the regulator asks |
| Lab 4.5 | Stop prompt changes from reopening old holes |
| Lab 4.6 | An AI firewall in both directions |
| Lab 5.1 | Threat model the assistant before the design review |
| Lab 5.2 | Keep the threat model next to the code |
| Lab 5.3 | Too many threats, one sprint |
| Lab 5.4 | The airline wants a threat model by Friday |
| Lab 5.5 | Audit the fraud model before the regulator does |
| Lab 5.6 | Sign-off for an agent that can spend money |
| Lab 5.7 | A small feature that changes the risk picture |
| Lab 6.1 | A customer wants our ingredients list |
| Lab 6.2 | Is our image already vulnerable? |
| Lab 6.3 | Make the build refuse a swapped package |
| Lab 6.4 | Our internal package name is public now |
| Lab 6.5 | Release the model without a pickle |
| Lab 6.6 | Prove the model we ship is the model we built |
| Lab 7.1 | Stop the worm at the first inbox |
| Lab 7.2 | Is the vendor's fine-tuned model hiding something? |
| Lab 7.3 | An audit trail no one can quietly rewrite |
| Lab 7.4 | Which of our AI systems does the EU AI Act care about? |
| Capstone | Secure Nonna from end to end |

## Updating and starting over

- Get the latest files: `cd ~/aisec/labs && git pull`
- Undo every change inside one lab: go into that lab's folder and run `git checkout -- . && git clean -fdx`

## Safety

Some labs build deliberately vulnerable services and booby-trapped model files. They are harmless by design
(the worst they do is write a text file), but run them only inside the lab VM, with its network set to NAT.
Never point these tools at systems you do not own or have written permission to test.
