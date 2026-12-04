"""Training helper with a few AI-specific mistakes for the semgrep rules to find."""
import torch
from transformers import AutoModelForCausalLM

base = AutoModelForCausalLM.from_pretrained("some-org/new-model", trust_remote_code=True)
state = torch.load("models/checkpoint.pt")
safe_state = torch.load("models/checkpoint.pt", weights_only=True)
