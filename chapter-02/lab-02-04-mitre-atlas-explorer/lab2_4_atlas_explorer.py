"""Lab 2.4: Explore MITRE ATLAS from its official data file.
Usage:  python lab2_4_atlas_explorer.py [keyword]"""
import sys, yaml, pathlib, collections

path = pathlib.Path("atlas-data/dist/v6/ATLAS-latest.yaml")
data = yaml.safe_load(path.read_text())
print("ATLAS release:", data["collection"]["version"])

tactics, techniques = data["tactics"], data["techniques"]
# Work out the matrix order and which techniques belong to which tactic.
order, members = {}, collections.defaultdict(list)
for src, rels in data["relationships"].items():
    for rel_list in rels.values():
        for r in rel_list:
            if r["relationship-type"] == "sequences" and r["source"] == "ATLAS-matrix":
                order[r["target"]] = r["position"]
            elif r["relationship-type"] == "achieves" and r["target"] in tactics:
                members[r["target"]].append(r["source"])

print(f"{len(tactics)} tactics, {len(techniques)} techniques and sub-techniques, "
      f"{len(data['mitigations'])} mitigations, {len(data['case-studies'])} case studies\n")
for tid in sorted(order, key=order.get):
    top = [t for t in members[tid] if t.count(".") == 1]
    print(f"{order[tid]:2}. {tactics[tid]['name']:<22} ({tid})  {len(top)} techniques")

if len(sys.argv) > 1:
    kw = sys.argv[1].lower()
    print(f"\nTechniques matching '{kw}':")
    for tid, t in sorted(techniques.items()):
        if kw in t["name"].lower():
            print(f"  {tid:<14} {t['name']}")
    print(f"\nCase studies matching '{kw}':")
    for cid, c in sorted(data["case-studies"].items()):
        if kw in (c["name"] + c.get("summary", c.get("description", ""))).lower():
            print(f"  {cid:<12} {c['name']}")
