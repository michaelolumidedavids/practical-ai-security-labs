"""Lab 5.3: OWASP Risk Rating Methodology calculator.

Each threat gets 16 scores from 0 to 9 (8 for likelihood, 8 for impact).
    python risk_rating.py threats_to_rate.json
"""
import json
import sys

LIKELIHOOD = ["skill_level", "motive", "opportunity", "size",            # threat agent
              "ease_of_discovery", "ease_of_exploit", "awareness",
              "intrusion_detection"]                                     # vulnerability
TECHNICAL = ["loss_of_confidentiality", "loss_of_integrity",
             "loss_of_availability", "loss_of_accountability"]
BUSINESS = ["financial_damage", "reputation_damage", "non_compliance",
            "privacy_violation"]

# Overall severity = MATRIX[impact level][likelihood level]
MATRIX = {
    "HIGH":   {"LOW": "Medium", "MEDIUM": "High",   "HIGH": "Critical"},
    "MEDIUM": {"LOW": "Low",    "MEDIUM": "Medium", "HIGH": "High"},
    "LOW":    {"LOW": "Note",   "MEDIUM": "Low",    "HIGH": "Medium"},
}


def level(score):
    return "LOW" if score < 3 else "MEDIUM" if score < 6 else "HIGH"


def rate(threat):
    s = threat["scores"]
    for key in LIKELIHOOD + TECHNICAL + BUSINESS:
        if not 0 <= s[key] <= 9:
            raise ValueError(f"{threat['name']}: {key} must be 0 to 9")
    like = sum(s[k] for k in LIKELIHOOD) / len(LIKELIHOOD)
    tech = sum(s[k] for k in TECHNICAL) / len(TECHNICAL)
    biz = sum(s[k] for k in BUSINESS) / len(BUSINESS)
    # OWASP: use business impact when you have good business information
    impact = biz if threat.get("use_business_impact", True) else tech
    return like, tech, biz, MATRIX[level(impact)][level(like)]


threats = json.load(open(sys.argv[1]))
rows = []
for t in threats:
    like, tech, biz, severity = rate(t)
    rows.append((t["name"], like, tech, biz, severity))

order = ["Critical", "High", "Medium", "Low", "Note"]
rows.sort(key=lambda r: order.index(r[4]))
print(f"{'Threat':44s} {'Likelihood':12s} {'Technical':12s} {'Business':12s} Severity")
for name, like, tech, biz, sev in rows:
    cells = [f"{v:4.2f} {level(v):6s}" for v in (like, tech, biz)]
    print(f"{name:44s} {cells[0]} {cells[1]} {cells[2]} {sev}")
