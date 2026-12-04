"""Lab 7.4: turn an AI inventory into a first-pass EU AI Act risk register.

This is a learning aid, not legal advice. It sorts each system into the
Act's four tiers with simple yes/no questions so you know where to look
first. A lawyer and the official text make the final call.

    python lab7_4_ai_register.py ai_inventory.yaml
"""
import sys

import yaml

TIERS = {
    "PROHIBITED": "Stop. Banned practice under Article 5.",
    "HIGH-RISK": "Risk management, data governance, logging, human oversight, "
                 "conformity assessment. Annex III systems: from 2 Dec 2027; "
                 "Annex I products: from 2 Aug 2028.",
    "TRANSPARENCY": "Article 50 duties from 2 Aug 2026: tell people they are "
                    "talking to AI, and mark AI-generated media.",
    "MINIMAL": "No AI Act duties beyond AI literacy (Article 4). Voluntary codes.",
}


def classify(q):
    if q["social_scoring_or_manipulation"] or q["generates_intimate_images_of_real_people"]:
        return "PROHIBITED"
    if q["used_for_hiring_credit_education_or_essential_services"] or q["safety_component_of_regulated_product"]:
        return "HIGH-RISK"
    if q["talks_directly_to_people"] or q["generates_synthetic_media"]:
        return "TRANSPARENCY"
    return "MINIMAL"


systems = yaml.safe_load(open(sys.argv[1]))
print(f"{'System':30s} {'Owner':13s} {'EU AI Act tier':15s} GDPR check")
for s in systems:
    q = s["questions"]
    missing = [k for k in ("social_scoring_or_manipulation", "generates_intimate_images_of_real_people",
                           "used_for_hiring_credit_education_or_essential_services",
                           "safety_component_of_regulated_product", "talks_directly_to_people",
                           "generates_synthetic_media", "processes_personal_data") if k not in q]
    if missing:
        raise SystemExit(f"{s['name']}: unanswered questions {missing}")
    s["tier"] = classify(q)
    print(f"{s['name']:30s} {s['owner']:13s} {s['tier']:15s} "
          f"{'needed' if q['processes_personal_data'] else 'no'}")
    if s.get("notes"):
        print(f"    note: {s['notes']}")

print("\nWhat each tier means for you:")
for tier in sorted({s["tier"] for s in systems}, key=list(TIERS).index):
    print(f"  {tier:13s} {TIERS[tier]}")
