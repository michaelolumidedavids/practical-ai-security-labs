"""Lab 2.3: LLMs are stateless. The 'memory' you see in chat apps is the app
re-sending the whole conversation every time (and it all uses the context window)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from common.llm import chat

print("--- Two separate API calls (no history) ---")
chat([{"role": "user", "content": "Remember this: my hobby is polo."}], temperature=0)
print(chat([{"role": "user", "content": "What is my hobby?"}], temperature=0))

print("\n--- Same question, but the app re-sends the history ---")
history = [{"role": "user", "content": "Remember this: my hobby is polo."}]
history.append({"role": "assistant", "content": chat(history, temperature=0)})
history.append({"role": "user", "content": "What is my hobby?"})
print(chat(history, temperature=0))
