"""Tiny helper for talking to the local Ollama server used in the labs."""
import os
import requests

OLLAMA = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434")
MODEL = os.environ.get("LAB_MODEL", "llama3.2:3b")


def chat(messages, model=MODEL, **options):
    """Send a list of {"role": ..., "content": ...} messages and return the reply text."""
    body = {"model": model, "messages": messages, "stream": False}
    if options:
        body["options"] = options
    r = requests.post(f"{OLLAMA}/api/chat", json=body, timeout=300)
    r.raise_for_status()
    return r.json()["message"]["content"]


def ask(system, user, **options):
    """Convenience wrapper: one system prompt plus one user message."""
    return chat([{"role": "system", "content": system},
                 {"role": "user", "content": user}], **options)


def chat_raw(messages, model=MODEL, tools=None, **options):
    """Return the full JSON response (needed for tool calls and token counts)."""
    body = {"model": model, "messages": messages, "stream": False}
    if tools:
        body["tools"] = tools
    if options:
        body["options"] = options
    r = requests.post(f"{OLLAMA}/api/chat", json=body, timeout=300)
    r.raise_for_status()
    return r.json()
