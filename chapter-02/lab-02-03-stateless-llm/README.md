# Lab 2.3: Prove that LLMs are stateless

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 10 minutes |
| Level | beginner |
| Tools | Ollama API |
| Folder | chapter-02/lab-02-03-stateless-llm |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Show that "chat memory" is just the application re-sending the history.

## Scenario challenge

**Who is really remembering the conversation?**

During a security review of a customer chat app, a developer claims the model "remembers" each customer. The reviewer suspects the application is re-sending the full history on every call, which would mean the history is stored somewhere and could leak. Prove which one is true.

**Your brief**

- Call the model twice without history and show it forgets.
- Call it again with the history re-sent and show it "remembers".
- List where chat history must therefore be stored and protected.

**Done when**

- You have output showing both behaviours.
- You can name two security consequences of statelessness.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab2_3_stateless.py`

## Before you start

1. Open a terminal in the lab VM: press Ctrl + Alt + T.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-02/lab-02-03-stateless-llm
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.
3. Ollama running with `llama3.2:3b`. Check: `curl -s http://127.0.0.1:11434/api/tags` must show `llama3.2:3b`. If it prints nothing: `sudo systemctl start ollama`.

## Solution walkthrough

### Step 1

```bash
python lab2_3_stateless.py
```

*Output (wording will differ):*
```text
--- Two separate API calls (no history) ---
I don't know your hobby.

--- Same question, but the app re-sends the history ---
Your hobby is polo.
```

### Step 2: Why this matters for security

- Whatever the app places in that history (system prompt, earlier messages, retrieved documents) is visible to the model and can be leaked by it.
- If the app stores history on the client side, a user may be able to edit "what the assistant said earlier" and steer the model.
- Long histories use the context window and cost money on every call.

## You are done when

You can explain where "memory" lives in a chat application.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section 2.2 How an LLM works, step by step: the context window, and why LLMs have no memory
- Section LLM06 Sensitive Information Disclosure: sensitive information in stored conversations

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
