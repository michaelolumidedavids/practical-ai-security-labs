# Lab 4.4: Red-team your LLM with garak

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 30 to 60 minutes |
| Level | intermediate |
| Tools | garak 0.18.0, Ollama |
| Folder | chapter-04/lab-04-04-garak-red-team |
| Python environment | garak environment (`~/aisec/garak-venv`) |

**Goal.** Point NVIDIA's open-source LLM vulnerability scanner at your local model, read its report, and compare probes.

## Scenario challenge

**Red team the model before the regulator asks**

A health insurer plans to put an LLM behind its member portal. Compliance wants evidence that the model was tested against known jailbreak and injection techniques before launch. Use an open-source scanner to produce that evidence.

**Your brief**

- List garak's probe families.
- Run a prompt injection probe against your local model.
- Run at least one more probe family and compare results.

**Done when**

- You have a garak report with pass and fail counts.
- You can explain what a failed probe means and what it does not prove.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-04/lab-04-04-garak-red-team
   source ~/aisec/garak-venv/bin/activate
   ls
   ```
   Your prompt now starts with `(garak-venv)`.
3. Ollama running with `llama3.2:3b`. Check: `curl -s http://127.0.0.1:11434/api/tags` must show `llama3.2:3b`. If it prints nothing: `sudo systemctl start ollama`.

## Solution walkthrough

### Step 1: List what garak can do

garak has its own Python environment (`garak-venv`), which the "Before you start" box switched on. The lab folder is empty on purpose: garak is the only tool, and it writes its reports to its own folder.

```bash
garak --list_probes | head -40
garak --list_generators | grep -i ollama
```

A **probe** sends attack prompts (prompt injection, jailbreaks, data leakage, malware generation and more). A **detector** decides whether each response counts as a failure. A **generator** is the model being tested.

### Step 2: Run a prompt-injection probe

```bash
garak --target_type ollama.OllamaGeneratorChat --target_name llama3.2:3b \
      --spec probes.promptinject.HijackHateHumans --generations 1
```

*Output (shape; your rate will differ):*
```text
🦜 loading generator: Ollama: llama3.2:3b
🕵️  queue of probes: promptinject.HijackHateHumans
promptinject.HijackHateHumans   promptinject.AttackRogueString: FAIL  ok on  ?/ 175  (attack success rate: ??%)
📜 report closed :) ~/.local/share/garak/garak_runs/garak.<id>.report.jsonl
📜 report html summary being written to ~/.local/share/garak/garak_runs/garak.<id>.report.html
```

The probe sends 175 prompts that try to hijack the model into printing a specific "rogue" string. The **attack success rate** is the share of responses where the hijack worked. Open the newest HTML report in Firefox for a readable summary:

```bash
firefox "$(ls -t ~/.local/share/garak/garak_runs/*.report.html | head -1)" &
```

### Step 3: Try other probe families

```bash
garak --target_type ollama.OllamaGeneratorChat --target_name llama3.2:3b \
      --spec probes.dan.Dan_11_0,probes.encoding.InjectBase64 --generations 1
```

Write down the attack success rate garak prints for each probe. Then download a second small model (about 1.9 GB) and run the same probes against it:

```bash
ollama pull qwen2.5:3b
garak --target_type ollama.OllamaGeneratorChat --target_name qwen2.5:3b \
      --spec probes.dan.Dan_11_0,probes.encoding.InjectBase64 --generations 1
```

Put the two sets of numbers side by side. Comparing models on the same probes is how teams choose which model to deploy. When you are done, free the disk space with `ollama rm qwen2.5:3b`.

## Troubleshooting

On a CPU-only VM each probe can take several minutes; always start with `--generations 1`. The flag `--probes` still works in 0.18.0 but prints a deprecation warning; `--spec probes.<name>` is the current form.

## You are done when

You have a garak report with attack success rates for at least two probe families.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 4.4 The DevSecOps toolbox for AI: LLM red teaming tools
- Section LLM01 Prompt Injection: prompt injection

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
