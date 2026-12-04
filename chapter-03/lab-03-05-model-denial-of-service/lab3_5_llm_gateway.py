"""Lab 3.5: Stop model denial of service / unbounded consumption with a small gateway.
Controls: per-client rate limit, input size limit, output token cap, context cap,
timeout, and a daily token budget per API key."""
import sys, time, pathlib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from flask import Flask, request, jsonify
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from common.llm import chat_raw

app = Flask(__name__)
limiter = Limiter(get_remote_address, app=app, storage_uri="memory://")

MAX_INPUT_CHARS = 2000          # roughly 500 tokens of English
MAX_OUTPUT_TOKENS = 256         # Ollama option num_predict
CONTEXT_TOKENS = 2048           # Ollama option num_ctx
DAILY_BUDGET = 20000            # tokens per key per day
spent = collections.Counter()

@app.post("/v1/ask")
@limiter.limit("5 per minute")
def ask():
    key = request.headers.get("X-API-Key", "anonymous")
    prompt = (request.get_json(force=True) or {}).get("prompt", "")
    if len(prompt) > MAX_INPUT_CHARS:
        return jsonify(error=f"prompt too long ({len(prompt)} chars, max {MAX_INPUT_CHARS})"), 413
    if spent[key] >= DAILY_BUDGET:
        return jsonify(error="daily token budget exhausted"), 429
    t0 = time.time()
    r = chat_raw([{"role": "user", "content": prompt}],
                 num_predict=MAX_OUTPUT_TOKENS, num_ctx=CONTEXT_TOKENS)
    used = r.get("prompt_eval_count", 0) + r.get("eval_count", 0)
    spent[key] += used
    app.logger.warning("key=%s tokens=%s total_today=%s secs=%.1f", key, used, spent[key], time.time() - t0)
    return jsonify(answer=r["message"]["content"], tokens_used=used, tokens_left=DAILY_BUDGET - spent[key])

if __name__ == "__main__":
    app.run(port=5005)
