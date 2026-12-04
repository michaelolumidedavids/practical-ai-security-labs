"""Capstone, step 2: add two new parts to the Lab 5.2 threat model.

Run it inside ~/aisec/capstone after copying tm_nonna.py there:
    python ~/aisec/labs/capstone/extend_threat_model.py

It adds:
  * a third-party email API in its own trust boundary (where the shopping lists go), and
  * a "Recipe editor" who uploads documents into the RAG vector store.
"""
from pathlib import Path

path = Path("tm_nonna.py")
if not path.exists():
    raise SystemExit("tm_nonna.py not found here. Copy it in first (see the capstone README).")
text = path.read_text()
if "Capstone additions" in text:
    raise SystemExit("tm_nonna.py already contains the capstone additions. Nothing to do.")

extra = '''# Capstone additions: the outside email provider, and staff who upload recipes.
email_zone = Boundary("Email provider")
provider = Process("Third-party email API")
provider.inBoundary = email_zone
editor = Actor("Recipe editor")
editor.inBoundary = internet
for name, src, dst, proto in [
    ("Shopping list email", mailer, provider, "HTTPS"),
    ("Upload recipe document", editor, vectors, "HTTPS"),
]:
    flow = Dataflow(src, dst, name)
    flow.protocol = proto

'''
marker = 'if __name__ == "__main__":'
if marker not in text:
    raise SystemExit("Could not find the end of tm_nonna.py. Copy a fresh tm_nonna.py and try again.")
path.write_text(text.replace(marker, extra + marker))
print("Added the third-party email API and the recipe editor to tm_nonna.py.")
