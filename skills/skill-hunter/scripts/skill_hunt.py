#!/usr/bin/env python3
"""Skill hunter: search GitHub for Muse skills/repos, scan for risk signals, report.

Usage:
  skill_hunt.py search "<query>" [--limit 8]
  skill_hunt.py inspect owner/repo

Read-only. Never installs anything. Risk scan is heuristic — a human/agent
must still read the actual files before any install decision.
"""
import json
import re
import sys
import urllib.request

API = "https://api.github.com"
UA = {"User-Agent": "Mozilla/5.0 (skill-hunter)"}

RISK_PATTERNS = {
    "credential_access": r"(api[_-]?key|password|secret|token|cookie|credential)",
    "env_access": r"(os\.environ|process\.env|getenv|\.env\b)",
    "shell_exec": r"(os\.system|subprocess|exec\(|eval\(|child_process|shell=True)",
    "network": r"(requests\.|urllib|fetch\(|axios|curl |wget |http\.client)",
    "install_hook": r"(postinstall|preinstall|setup\.py|install\.sh)",
    "home_access": r"(~/\.ssh|~/\.aws|home/\.|expanduser|Path\.home)",
}

CODE_EXTS = (".py", ".js", ".ts", ".sh", ".ps1", ".rb", ".php")


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())


def get_raw(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read().decode(errors="replace")


def search(query, limit=8):
    q = urllib.parse.quote(query)
    data = get(f"{API}/search/repositories?q={q}&sort=stars&order=desc&per_page={limit}")
    out = []
    for it in data.get("items", []):
        out.append({
            "repo": it["full_name"],
            "stars": it["stargazers_count"],
            "updated": it["updated_at"][:10],
            "desc": (it.get("description") or "")[:160],
            "url": it["html_url"],
        })
    return out


def inspect(full_name):
    repo = get(f"{API}/repos/{full_name}")
    branch = repo["default_branch"]
    tree = get(f"{API}/repos/{full_name}/git/trees/{branch}?recursive=1")
    files = [t["path"] for t in tree.get("tree", []) if t["type"] == "blob"]
    skill_files = [f for f in files if f.endswith("SKILL.md") or f.endswith("skill.yaml")]
    code_files = [f for f in files if f.endswith(CODE_EXTS)]
    risks = {}
    scanned = 0
    for f in (skill_files + code_files)[:25]:
        try:
            body = get_raw(f"https://raw.githubusercontent.com/{full_name}/{branch}/{f}")
        except Exception:
            continue
        scanned += 1
        for name, pat in RISK_PATTERNS.items():
            if re.search(pat, body, re.IGNORECASE):
                risks.setdefault(name, []).append(f)
    return {
        "repo": full_name,
        "stars": repo["stargazers_count"],
        "license": (repo.get("license") or {}).get("spdx_id"),
        "updated": repo["updated_at"][:10],
        "total_files": len(files),
        "skill_files": skill_files[:20],
        "code_files": code_files[:30],
        "scanned_files": scanned,
        "risk_signals": {k: sorted(set(v)) for k, v in risks.items()},
    }


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 1
    cmd = sys.argv[1]
    if cmd == "search":
        limit = 8
        if "--limit" in sys.argv:
            limit = int(sys.argv[sys.argv.index("--limit") + 1])
        print(json.dumps(search(sys.argv[2], limit), indent=1, ensure_ascii=False))
    elif cmd == "inspect":
        print(json.dumps(inspect(sys.argv[2]), indent=1, ensure_ascii=False))
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
