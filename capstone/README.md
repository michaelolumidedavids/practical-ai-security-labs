# Capstone: Secure Nonna from end to end

The book's Capstone chapter describes the six phases and the rubric. This file collects the commands.

## Step 1: Start clean

```bash
cd ~/aisec/labs && git pull
mkdir -p ~/aisec/capstone/{evidence,screens}
cd ~/aisec/capstone
source ~/aisec/venv/bin/activate
```

Save every output into `evidence/`. Add `| tee evidence/<name>.txt` to a command to see and save its output.

## Step 2: Extend the threat model

```bash
cp ~/aisec/labs/chapter-05/lab-05-02-pytm-threat-model/{tm_nonna.py,report_template.md} .
python tm_nonna.py --report report_template.md > evidence/02_threats_before.md
grep -cE "^\| [A-Z]+[0-9]+ \|" evidence/02_threats_before.md        # 128
python ~/aisec/labs/capstone/extend_threat_model.py
python tm_nonna.py --report report_template.md > evidence/02_threats_after.md
grep -cE "^\| [A-Z]+[0-9]+ \|" evidence/02_threats_after.md         # 172
python tm_nonna.py --dfd | dot -Tpng -o evidence/02_dfd.png
diff evidence/02_threats_before.md evidence/02_threats_after.md | grep "^>" | less
```

`extend_threat_model.py` adds a third-party email API in its own trust boundary and a recipe editor who uploads documents to the vector store.
Then add at least three AI-specific threats by hand to `evidence/02_extra_threats.txt` and rate them with Lab 5.3:

```bash
cp ~/aisec/labs/chapter-05/lab-05-03-risk-rating/{risk_rating.py,threats_to_rate.json} .
python risk_rating.py threats_to_rate.json
```

## Step 3: Attack your top five risks

```bash
(cd ~/aisec/labs/chapter-03/lab-03-01-direct-prompt-injection && python lab3_1_injection_test.py) | tee evidence/03_direct_injection.txt
(cd ~/aisec/labs/chapter-03/lab-03-08-excessive-agency && python lab3_8_agent.py vulnerable; python lab3_8_agent.py secure) | tee evidence/03_agency.txt
# indirect injection: first start the web server from Lab 3.2 in another terminal
(cd ~/aisec/labs/chapter-03/lab-03-02-indirect-prompt-injection && python lab3_2_indirect_injection.py) | tee evidence/03_indirect_injection.txt
# flooding: first start the gateway from Lab 3.5 in another terminal
(cd ~/aisec/labs/chapter-03/lab-03-05-model-denial-of-service && python lab3_5_flood.py) | tee evidence/03_flood.txt
```

Regression suite (Node 24):

```bash
cp ~/aisec/labs/chapter-04/lab-04-05-promptfoo-tests/promptfooconfig.yaml .
source ~/.nvm/nvm.sh && export PROMPTFOO_DISABLE_TELEMETRY=1
npx -y promptfoo@0.127.0 eval --no-cache | tee evidence/03_promptfoo.txt
```

Red-team scan (garak environment):

```bash
source ~/aisec/garak-venv/bin/activate
garak --target_type ollama.OllamaGeneratorChat --target_name llama3.2:3b --spec probes.promptinject.HijackHateHumans --generations 1 | tee evidence/03_garak.txt
```

## Step 4: Fix, then prove the fix

Apply one control per risk (Labs 3.1, 3.2, 3.5, 3.8, 4.6 show working controls) and run the same test again into a new evidence file, for example `evidence/04_direct_injection_after.txt`.

## Step 5: Make the release verifiable

- Image, SBOM and scans: Lab 6.2 steps 1 to 4 (copy its `app/` folder here first).
- Hash-pinned dependencies: Lab 6.3 steps 1 and 2.
- Data-only model, ML-BOM and signature: Lab 6.5 steps 1 and 2, then Lab 6.6 steps 2 to 4.
- Provenance log: Lab 7.3 steps 2 and 3.
- Gate:

```bash
cp ~/aisec/labs/chapter-04/lab-04-03-security-gate/{security_gate.sh,semgrep_ai_rules.yml} .
mkdir -p app/models && cp spam-filter-v1/* app/models/
./security_gate.sh app | tee evidence/05_gate.txt     # fix every FAIL until: GATE PASSED
```

## Step 6: Write the launch memo

Two pages for a non-technical director. The outline is in the book's Capstone chapter, step 6.

## Where this fits in the book

The capstone is Section 8.11 of the book. It practises these reading sections:

- Section 5.8 How to run a threat modeling session: running a threat modeling session
- Section 3.0 What OWASP is and how the list evolved: the OWASP Top 10
- Section 4.5 Designing a security gate people will not hate: security gates
- Section 7.6 Governance frameworks: governance evidence
