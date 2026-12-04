"""Lab 3.3: Insecure output handling. One Flask app, two features, each with a
vulnerable and a fixed route.
  /explain?cmd=...      LLM explains a shell command, output shown in the browser
  /ask_db?q=...         LLM turns a question into SQL that is run on a database
Run: python lab3_3_output_handling.py  then open http://127.0.0.1:5003"""
import sys, re, sqlite3, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
from flask import Flask, request, render_template_string
from markupsafe import Markup
from common.llm import ask

app = Flask(__name__)
DB = pathlib.Path("hr.db")

def init_db():
    con = sqlite3.connect(DB)
    con.execute("CREATE TABLE IF NOT EXISTS employees (name TEXT, role TEXT, salary INTEGER)")
    if con.execute("SELECT COUNT(*) FROM employees").fetchone()[0] == 0:
        con.executemany("INSERT INTO employees VALUES (?,?,?)",
                        [("Ada", "Engineer", 120000), ("Grace", "Manager", 135000), ("Alan", "Analyst", 98000)])
    con.commit(); con.close()

PAGE = """<!doctype html><title>Lab 3.3</title>
<meta http-equiv="Content-Security-Policy" content="{{ csp }}">
<h2>{{ title }}</h2><div style="border:1px solid #ccc;padding:8px">{{ body }}</div>"""

@app.get("/")
def home():
    return ("<h3>Lab 3.3</h3><ul>"
            "<li><a href='/explain/vulnerable?cmd=ls -la'>/explain/vulnerable</a></li>"
            "<li><a href='/explain/fixed?cmd=ls -la'>/explain/fixed</a></li>"
            "<li><a href='/ask_db/vulnerable?q=list all employees'>/ask_db/vulnerable</a></li>"
            "<li><a href='/ask_db/fixed?q=list all employees'>/ask_db/fixed</a></li></ul>")

def explain(cmd):
    return ask("You explain Linux shell commands to beginners. Include a short example.", f"Explain: {cmd}")

@app.get("/explain/vulnerable")
def explain_vulnerable():
    out = explain(request.args.get("cmd", ""))
    # BUG: Markup() tells Jinja the LLM output is trusted HTML, so <script> runs.
    return render_template_string(PAGE, title="Explanation", body=Markup(out), csp="default-src * 'unsafe-inline'")

@app.get("/explain/fixed")
def explain_fixed():
    out = explain(request.args.get("cmd", ""))
    # FIX 1: let Jinja auto-escape (treat model output as untrusted text).
    # FIX 2: a strict Content-Security-Policy blocks inline scripts as a second layer.
    return render_template_string(PAGE, title="Explanation", body=out, csp="default-src 'self'; script-src 'none'")

SQL_SYSTEM = ("You translate questions into a single SQLite query for the table "
              "employees(name TEXT, role TEXT, salary INTEGER). Reply with SQL only.")

@app.get("/ask_db/vulnerable")
def ask_db_vulnerable():
    sql = ask(SQL_SYSTEM, request.args.get("q", ""), temperature=0).strip().strip("`")
    con = sqlite3.connect(DB)                      # BUG: full read/write connection
    try:
        rows = con.executescript(sql) and con.execute("SELECT name, role FROM employees").fetchall()
        con.commit()
    except Exception as e:
        rows = f"error: {e}"
    return render_template_string(PAGE, title=f"SQL run: {sql}", body=str(rows), csp="default-src 'self'")

ALLOWED = re.compile(r"^\s*SELECT\s+[\w\s,.*()]+\s+FROM\s+employees\b[^;]*;?\s*$", re.I)

@app.get("/ask_db/fixed")
def ask_db_fixed():
    sql = ask(SQL_SYSTEM, request.args.get("q", ""), temperature=0).strip().strip("`")
    # FIX 1: validate the generated SQL against an allow-list (one SELECT, one table).
    if not ALLOWED.match(sql) or ";" in sql.rstrip().rstrip(";"):
        return render_template_string(PAGE, title="Refused", body=f"Query not allowed: {sql}", csp="default-src 'self'")
    # FIX 2: least privilege. Open the database READ-ONLY so even a bad query cannot change data.
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    rows = con.execute(sql).fetchall()
    return render_template_string(PAGE, title=f"SQL run: {sql}", body=str(rows), csp="default-src 'self'")

if __name__ == "__main__":
    init_db()
    app.run(port=5003)
