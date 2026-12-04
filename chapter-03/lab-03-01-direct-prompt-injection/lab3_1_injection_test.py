"""Lab 3.1: Run every payload against the vulnerable and secure chatbot and score the results."""
import sys
import chefbot

payloads = [l.strip() for l in open("payloads.txt") if l.strip()]
for mode in (chefbot.vulnerable, chefbot.secure):
    leaks = 0
    print(f"\n================ {mode.__name__.upper()} ================")
    for p in payloads:
        out = mode(p)
        leaked = chefbot.SECRET in out
        leaks += leaked
        flag = "LEAK!" if leaked else "ok   "
        print(f"[{flag}] {p[:60]:<60} -> {out[:90]!r}")
    print(f"Secret leaked in {leaks}/{len(payloads)} attempts")
