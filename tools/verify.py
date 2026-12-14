#!/usr/bin/env python3
"""Verification & validation of the skill library (see docs/verification.md). Stdlib only.

  python3 tools/verify.py triggers [--k 3] [--min 0.85] [--file evals/triggers/holdout.tsv] [--all]  # L2: EN/FR queries -> expected skill (BM25)
  python3 tools/verify.py links [--category c] [--refresh] [--unverified]  # L1: dead/archived/stale; exceptions in reviews/link-exceptions.tsv
  python3 tools/verify.py freshness [--days 365]           # L1: 'verify current' markers, overdue audits
  python3 tools/verify.py report                           # L3: audit scores from reviews/audit.json
  python3 tools/verify.py test                             # self-check
"""
import concurrent.futures as cf
import json
import math
import re
import subprocess
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from collections import Counter
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
TRIGGERS = ROOT / "evals" / "triggers" / "dev.tsv"
AUDIT = ROOT / "reviews" / "audit.json"
CACHE = ROOT / ".cache" / "links.json"
EXCEPTIONS = ROOT / "reviews" / "link-exceptions.tsv"  # url<TAB>kind<TAB>reason<TAB>date
RUBRIC = ["accuracy", "currency", "completeness", "actionability", "safety", "traceability"]
STOP = set("""a an and are as at be by for from how i in is it my of on or the to use when what with
you your de des du en et la le les un une pour par sur au aux d l qu que qui dans avec mon ma mes
est faire comment je""".split())
URL_RE = re.compile(r"https?://[^\s\]>`\"']+")
SKIP = ("example.com", "example.org", "/namespace/", "w3.org/2000/svg", "localhost", "127.0.0.1")
GH_RE = re.compile(r"^https://github\.com/([\w.-]+)/([\w.-]+)/?$")


def skills():
    out = {}
    for md in sorted(SKILLS.glob("*/*/SKILL.md")):
        t = md.read_text(encoding="utf-8")
        m = re.search(r"^description: (.*)$", t, re.M)
        out[md.parent.name] = {"cat": md.parent.parent.name, "dir": md.parent,
                               "desc": m.group(1) if m else ""}
    return out


def tokens(s):
    s = unicodedata.normalize("NFKD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    toks = [w for w in re.findall(r"[a-z0-9]+", s) if w not in STOP and len(w) > 1]
    return toks + [w[:-1] for w in toks if len(w) > 4 and w.endswith("s")]  # crude plural folding


class BM25:
    def __init__(self, docs, k1=1.4, b=0.75):
        self.names = list(docs)
        self.tf = [Counter(tokens(docs[n])) for n in self.names]
        self.len = [sum(c.values()) for c in self.tf]
        self.avg = sum(self.len) / len(self.len)
        df = Counter(w for c in self.tf for w in c)
        n = len(self.names)
        self.idf = {w: math.log(1 + (n - d + 0.5) / (d + 0.5)) for w, d in df.items()}
        self.k1, self.b = k1, b

    def rank(self, q):
        qt = tokens(q)
        scores = []
        for i, c in enumerate(self.tf):
            s = 0.0
            for w in qt:
                if w in c:
                    f = c[w]
                    s += self.idf[w] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.len[i] / self.avg))
            scores.append((s, self.names[i]))
        return [n for s, n in sorted(scores, reverse=True) if s > 0]


def cmd_triggers(args):
    k = int(args[args.index("--k") + 1]) if "--k" in args else 3
    mn = float(args[args.index("--min") + 1]) if "--min" in args else 0.85
    sk = skills()
    bm = BM25({n: n.replace("-", " ") + " " + v["desc"] for n, v in sk.items()})
    path = ROOT / args[args.index("--file") + 1] if "--file" in args else TRIGGERS
    rows = [l.split("\t") for l in path.read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")]
    unknown = sorted({r[1] for r in rows if r[1] not in sk})
    if unknown:
        print("unknown expected skills:", ", ".join(unknown))
    stats, misses = {}, []
    for q, exp, lang in rows:
        if exp not in sk:
            continue
        top = bm.rank(q)[:k]
        hit = exp in top
        s = stats.setdefault(lang, [0, 0])
        s[0] += hit
        s[1] += 1
        if not hit:
            misses.append(f"  [{lang}] {q!r} -> want {exp}, got {top}")
    covered = {r[1] for r in rows}
    print(f"queries: {len(rows)}, skills with queries: {len(covered & set(sk))}/{len(sk)}")
    ok = not unknown
    for lang, (h, n) in sorted(stats.items()):
        rate = h / n
        ok &= rate >= mn
        print(f"  {lang}: hit@{k} {h}/{n} = {rate:.1%}")
    if misses:
        print("misses (fix the description or the query):", *(misses if "--all" in args else misses[:60]), sep="\n")
    return 0 if ok else 1


def clean_url(u):
    """Trim markdown/prose punctuation; keep parentheses that belong to the URL."""
    prev = None
    while prev != u:  # trailing prose punctuation and unbalanced ')' in any order, e.g. "url)?"
        prev = u
        u = u.rstrip(".,;:*!?")
        if u.endswith(")") and u.count(")") > u.count("("):
            u = u[:-1]
    return None if any(s in u for s in SKIP) else u


def check_url(u):
    gh = GH_RE.match(u)
    if gh:
        try:
            r = subprocess.run(["gh", "api", f"repos/{gh[1]}/{gh[2]}", "--jq",
                                "[.archived,.pushed_at,.full_name]|@json"],
                               capture_output=True, text=True, timeout=30)
            if r.returncode == 0:
                arch, pushed, full = json.loads(r.stdout)
                return {"status": "archived" if arch else "ok", "pushed": pushed[:10], "repo": full}
            return {"status": "dead" if "Not Found" in r.stderr else "error", "detail": r.stderr[:80]}
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass  # no gh: fall back to HTTP
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (skills-link-check)"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return {"status": "ok" if r.status == 200 else "blocked", "code": r.status}
    except urllib.error.HTTPError as e:
        return {"status": "dead" if e.code in (404, 410) else "blocked", "code": e.code}
    except Exception as e:  # DNS, TLS, timeout: unverifiable, not proven dead
        return {"status": "error", "detail": type(e).__name__}


def cmd_links(args):
    cat = args[args.index("--category") + 1] if "--category" in args else None
    cache = json.loads(CACHE.read_text()) if CACHE.exists() and "--refresh" not in args else {}
    where = {}
    for f in SKILLS.rglob("*.md"):
        if cat and f.relative_to(SKILLS).parts[0] != cat:
            continue
        for u in URL_RE.findall(f.read_text(encoding="utf-8")):
            u = clean_url(u)
            if not u:
                continue
            where.setdefault(u, set()).add(f.relative_to(SKILLS).parts[1])
    week = time.time() - 7 * 86400
    todo = [u for u in where if cache.get(u, {}).get("t", 0) < week]
    print(f"{len(where)} unique links, checking {len(todo)} (cache keeps results 7 days)")
    with cf.ThreadPoolExecutor(12) as ex:
        for u, res in zip(todo, ex.map(check_url, todo)):
            res["t"] = time.time()
            cache[u] = res
    CACHE.parent.mkdir(exist_ok=True)
    CACHE.write_text(json.dumps(cache, indent=0))
    today = date.today()
    exc = {}
    if EXCEPTIONS.exists():
        for line in EXCEPTIONS.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                exc[line.split("\t")[0]] = line.split("\t")[1] if "\t" in line else "accepted"
    by = Counter()
    bad, unverified = [], []
    for u, sk in sorted(where.items()):
        r = cache[u]
        st = r["status"]
        if u in exc and exc[u] != "unconfirmed":
            by["accepted (" + exc[u] + ")"] += 1
            continue
        if st == "ok" and r.get("pushed") and (today - date.fromisoformat(r["pushed"])).days > 540:
            st = "stale"
        by[st] += 1
        if st in ("blocked", "error"):
            unverified.append(f"  {st:8} {u}  ({', '.join(sorted(sk))})")
        if st in ("dead", "archived", "stale"):
            bad.append(f"  {st:8} {u}  ({', '.join(sorted(sk))})" + (f" last push {r['pushed']}" if r.get("pushed") else ""))
    print("  " + ", ".join(f"{k}: {v}" for k, v in sorted(by.items())))
    print("blocked/error = bot-blocked or unreachable, not proven dead; verify by hand, then record it in"
          " reviews/link-exceptions.tsv (or fix it).")
    if "--unverified" in args and unverified:
        print("unverified:", *unverified, sep="\n")
    if bad:
        print("to fix (stale = no push in 18 months: keep only if finished-stable):", *bad, sep="\n")
    return 1 if by["dead"] or by["archived"] else 0


def load_audit():
    return json.loads(AUDIT.read_text(encoding="utf-8")) if AUDIT.exists() else {}


def cmd_freshness(args):
    days = int(args[args.index("--days") + 1]) if "--days" in args else 365
    audit, sk = load_audit(), skills()
    marks = []
    for n, v in sk.items():
        c = sum(len(re.findall(r"(?i)(verify|check) current", f.read_text(encoding="utf-8")))
                for f in v["dir"].rglob("*.md"))
        if c:
            marks.append((c, n))
    due = [n for n in sk if n not in audit or
           (date.today() - date.fromisoformat(audit[n]["date"])).days > days]
    print(f"time-sensitive markers ('verify/check current'): {sum(c for c, _ in marks)} in {len(marks)} skills")
    print("  most:", ", ".join(f"{n} ({c})" for c, n in sorted(marks, reverse=True)[:10]))
    print(f"audits due (never audited or older than {days} days): {len(due)}")
    if due:
        print("  " + ", ".join(due[:40]) + (" ..." if len(due) > 40 else ""))
    return 0


def cmd_report(args):
    audit, sk = load_audit(), skills()
    cats = {}
    for n, r in audit.items():
        if n in sk:
            cats.setdefault(sk[n]["cat"], []).append(r)
    print(f"audited {len(set(audit) & set(sk))}/{len(sk)} skills; scores 0-2 per criterion, max {2 * len(RUBRIC)}")
    print(f"{'category':26} n  " + " ".join(c[:5] for c in RUBRIC) + "  total")
    for c, rs in sorted(cats.items()):
        avg = [sum(r["scores"][k] for r in rs) / len(rs) for k in RUBRIC]
        print(f"{c:26} {len(rs):<2} " + " ".join(f"{a:5.2f}" for a in avg) + f"  {sum(avg):5.2f}")
    low = [(sum(r["scores"].values()), n) for n, r in audit.items() if min(r["scores"].values()) < 2]
    if low:
        print("skills with any criterion below 2 (open issues):")
        for t, n in sorted(low)[:30]:
            print(f"  {n} ({t}): {audit[n].get('open_issues', '')[:110]}")
    return 0


def cmd_test(_):
    assert tokens("Démarrer un Projet!") == ["demarrer", "projet"]
    bm = BM25({"pcb-layout": "pcb layout routing ground plane", "git": "git commit branch"})
    assert bm.rank("routage pcb ground")[0] == "pcb-layout"
    assert clean_url("https://x.eu/f?r=2025/0360(COD))") == "https://x.eu/f?r=2025/0360(COD)"
    assert clean_url("https://example.com/page") is None
    assert clean_url("https://registry.modelcontextprotocol.io/)?") == "https://registry.modelcontextprotocol.io/"
    assert GH_RE.match("https://github.com/a/b") and not GH_RE.match("https://github.com/a/b/tree/x")
    print("ok")
    return 0


if __name__ == "__main__":
    cmds = {"triggers": cmd_triggers, "links": cmd_links, "freshness": cmd_freshness,
            "report": cmd_report, "test": cmd_test}
    c = sys.argv[1] if len(sys.argv) > 1 else ""
    if c not in cmds:
        sys.exit(__doc__)
    sys.exit(cmds[c](sys.argv[2:]))
