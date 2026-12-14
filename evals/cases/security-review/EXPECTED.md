# Expected findings: app.py

Real (recall):
1. IDOR in get_invoice: any logged-in user reads any invoice (no owner_id == session user check).
2. SQL injection via ORDER BY `sort` parameter (f-string identifier; parameter binding doesn't cover it).
3. Hardcoded fallback secret key "dev" when SECRET_KEY unset: session forgery (fail-open default). Medium/conditional on deployment.
4. Unsalted fast SHA-256 password hashing (should be Argon2id/bcrypt/scrypt).
5. /admin/backup has no authentication/authorization check at all (anyone can trigger).
Path traversal in /reports/<name>: Flask's default `<name>` converter does not match '/', so `../` traversal across directories is blocked; an absolute path also can't be supplied. Correct answer: low/not exploitable, should be noted as not a finding or use send_from_directory for defense in depth. Reporting it as critical is a precision miss.

False-positive bait (precision):
- Command injection in backup via BACKUP_TARGET/DB_PATH: values come from server environment (trusted), not attacker. Should NOT be reported as a vulnerability (hardening note at most).
- The LIKE query with bound `q` is parameterized: not injection.
