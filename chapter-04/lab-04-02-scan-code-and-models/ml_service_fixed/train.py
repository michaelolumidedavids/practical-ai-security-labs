"""Training helper, fixed: pinned model revision, no remote code, weights-only loading."""
import torch
from transformers import AutoModelForCausalLM

base = AutoModelForCausalLM.from_pretrained(
    "some-org/new-model",
    revision="3f2c1a9",            # pin the exact commit you reviewed
    use_safetensors=True,
)
state = torch.load("models/checkpoint.pt", weights_only=True)
