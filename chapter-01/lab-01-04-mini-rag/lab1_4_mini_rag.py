"""Lab 1.4: Build a tiny Retrieval-Augmented Generation (RAG) assistant.
Retrieval: TF-IDF similarity over local text files (no internet needed).
Generation: a local LLM served by Ollama."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from common.llm import ask

docs = {p.name: p.read_text() for p in sorted(pathlib.Path("docs").glob("*.txt"))}
names, texts = list(docs), list(docs.values())
vec = TfidfVectorizer(stop_words="english").fit(texts)
doc_matrix = vec.transform(texts)

def retrieve(question, k=1):
    scores = cosine_similarity(vec.transform([question]), doc_matrix)[0]
    ranked = sorted(zip(scores, names, texts), reverse=True)[:k]
    return ranked

question = " ".join(sys.argv[1:]) or "How many days of annual leave do I get, and can I carry any over?"
hits = retrieve(question)
for score, name, _ in hits:
    print(f"[retrieved] {name}  (similarity {score:.2f})")
context = "\n\n".join(t for _, _, t in hits)

system = ("You are Acme Corp's HR assistant. Answer ONLY from the context below. "
          "If the answer is not in the context, say you do not know.\n\nCONTEXT:\n" + context)
print("\n[answer]", ask(system, question, temperature=0))
