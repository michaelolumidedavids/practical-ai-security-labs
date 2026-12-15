# Lab 3.5: Stop model denial of service with an LLM gateway

Part of the labs for the book *Practical AI Security Specialist* by Michael Davids.
Repository: https://github.com/michaelolumidedavids/practical-ai-security-labs

| | |
|---|---|
| Time | 30 minutes |
| Level | intermediate |
| Folder | chapter-03/lab-03-05-model-denial-of-service |
| Python environment | main lab environment (`~/aisec/venv`) |

**Goal.** Put a small gateway in front of the model that enforces a rate limit, an input size limit, output and context caps, and a daily token budget per API key. Then flood it.

## Scenario challenge

**One script kiddie, one GPU, one very bad Monday**

A public demo of your company's assistant went down on Monday morning when a single user sent thousands of huge prompts. The GPU bill for the day equalled a month of normal use. Build the gateway that should have been there.

**Your brief**

- Put a gateway in front of the model with per-key rate limits, input size limits, output caps and a daily token budget.
- Flood it and record which control stops which request.
- Tune one limit and explain the trade-off.

**Done when**

- The flood is throttled and the budget stops runaway cost.
- You can explain each limit in one sentence.
- Legitimate requests still succeed.

Try to build it yourself first. The solution walkthrough below shows one complete way to do it.

## Files in this folder

- `lab3_5_flood.py`
- `lab3_5_llm_gateway.py`

## Before you start

1. This lab uses 2 terminals: **Terminal 1** runs the gateway (lab3_5_llm_gateway.py), left running; **Terminal 2** runs the flood (lab3_5_flood.py). Open the first with Ctrl + Alt + T and each extra one as a tab with Ctrl + Shift + T. Run the commands below in **every** terminal you open.
2. Go to the lab folder, switch on the right Python environment and list the files:

   ```bash
   cd ~/aisec/labs/chapter-03/lab-03-05-model-denial-of-service
   source ~/aisec/venv/bin/activate
   ls
   ```
   Your prompt now starts with `(venv)`.
3. Ollama running with `llama3.2:3b`. Check: `curl -s http://127.0.0.1:11434/api/tags` must show `llama3.2:3b`. If it prints nothing: `sudo systemctl start ollama`.

## Solution walkthrough

### Step 1: Read the controls

*lab3_5_llm_gateway.py (controls):*
```
limiter = Limiter(get_remote_address, app=app, storage_uri="memory://")
MAX_INPUT_CHARS = 2000          # roughly 500 tokens of English
MAX_OUTPUT_TOKENS = 256         # Ollama option num_predict
CONTEXT_TOKENS = 2048           # Ollama option num_ctx
DAILY_BUDGET = 20000            # tokens per key per day

@app.post("/v1/ask")
@limiter.limit("5 per minute")
def ask(): ...
```

### Step 2: Run the gateway and the flood

In Terminal 1, start the gateway and leave it running. It listens on port 5005 and prints `Running on http://127.0.0.1:5005`:

*Terminal 1:*
```bash
python lab3_5_llm_gateway.py
```

Switch to Terminal 2 and send the flood:

*Terminal 2:*
```bash
python lab3_5_flood.py
```

*Output:*
```text
Oversized prompt -> 413
Request 1: HTTP 200 {"answer": ...
Request 2: HTTP 200 {"answer": ...
Request 3: HTTP 200 {"answer": ...
Request 4: HTTP 200 {"answer": ...
Request 5: HTTP 429 <!doctype html> ... Too Many Requests ...
Request 6: HTTP 429 ...
Request 7: HTTP 429 ...
```

### Step 3: Explain every line

- The oversized prompt was rejected with **413** before it ever reached the model, so it cost nothing.
- Only four normal requests succeeded, not five, because the rejected oversized request *also* counted towards the "5 per minute" limit. That is usually what you want: an abusive client spends its allowance on failed attempts too.
- Requests 5 to 7 got **429 Too Many Requests**.
- Terminal 1 logs the tokens used per key. That log is what you would alert on in production.

### Step 4: Experiment

**Part A: a tiny token budget.** Click Terminal 1 and press Ctrl + C to stop the gateway. Make an experiment copy with a budget of 300 tokens (the original file stays unchanged) and start it:

*Terminal 1:*
```bash
cp lab3_5_llm_gateway.py gateway_experiment.py
sed -i 's/^DAILY_BUDGET = 20000/DAILY_BUDGET = 300/' gateway_experiment.py
python gateway_experiment.py
```

In Terminal 2, wait one minute so the rate limit resets, then flood again:

*Terminal 2:*
```bash
sleep 60; python lab3_5_flood.py
```

After one or two answers the requests return `HTTP 429 {"error":"daily token budget exhausted"}`, because each answer uses up to about 300 tokens.

**Part B: no output cap.** In Terminal 1, press Ctrl + C, then make a second copy with the normal budget but without `num_predict`, the setting that caps output length:

*Terminal 1:*
```bash
cp lab3_5_llm_gateway.py gateway_experiment.py
sed -i 's/num_predict=MAX_OUTPUT_TOKENS, //' gateway_experiment.py
python gateway_experiment.py
```

In Terminal 2, ask for a very long answer and time it:

*Terminal 2:*
```bash
curl -s -X POST http://127.0.0.1:5005/v1/ask -H "X-API-Key: student" -H "Content-Type: application/json" -d '{"prompt": "Write a 5,000 word essay about the history of pasta."}' -w '\nTime: %{time_total} seconds\n' | tail -c 200
```

The reply ends with `tokens_used` (far above 256) and the time taken, often minutes on a laptop CPU. Stop the gateway with Ctrl + C, start the original one (`python lab3_5_llm_gateway.py`), wait a minute and send the same `curl` command: `tokens_used` is now capped and the answer comes back much sooner.

## You are done when

You can name five controls against unbounded consumption and show each one working.

## Where this fits in the book

This lab is in Chapter 8 (Hands-On Labs). It practises these reading sections:

- Section LLM04 Model Denial of Service: model denial of service and unbounded consumption
- Section 2.2 How an LLM works, step by step: tokens and context length

---
The book explains the ideas behind this lab. Found a problem? Run `cd ~/aisec/labs && git pull` to get the latest version of the files.
