import os, sqlite3, subprocess, hashlib
from flask import Flask, request, send_file, jsonify, session

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev")
DB = os.environ.get("DB_PATH", "app.db")
REPORT_DIR = "/srv/reports"

def db():
    return sqlite3.connect(DB)

@app.get("/api/invoices/<int:invoice_id>")
def get_invoice(invoice_id):
    if "user_id" not in session:
        return "login required", 401
    row = db().execute("SELECT id, owner_id, amount FROM invoices WHERE id = ?", (invoice_id,)).fetchone()
    return jsonify(row)

@app.get("/api/search")
def search():
    order = request.args.get("sort", "id")
    q = request.args.get("q", "")
    rows = db().execute(f"SELECT id, amount FROM invoices WHERE memo LIKE ? ORDER BY {order}", (f"%{q}%",)).fetchall()
    return jsonify(rows)

@app.get("/reports/<name>")
def report(name):
    return send_file(os.path.join(REPORT_DIR, name))

@app.post("/admin/backup")
def backup():
    target = os.environ.get("BACKUP_TARGET", "/backups")
    subprocess.run(f"tar czf {target}/db.tgz {DB}", shell=True, check=True)
    return "ok"

@app.post("/api/register")
def register():
    pw = request.form["password"]
    h = hashlib.sha256(pw.encode()).hexdigest()
    db().execute("INSERT INTO users(email, pw) VALUES (?, ?)", (request.form["email"], h))
    return "ok"
