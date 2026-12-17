"""Collect build statistics from the private BridgeCoach Canada repository.

Only counts leave the private code: commit dates, lines of code per area, test and page
counts, bilingual string counts and the public price list. No source code, commit messages,
secrets or user data are copied.

    python tools/extract_stats.py PATH_TO_PRIVATE_REPO [--git PATH_TO_GIT] [--tests N --passed N]
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import pathlib
import re
import subprocess

OUT = pathlib.Path(__file__).resolve().parents[1] / "data" / "project_stats.json"

# Areas of the codebase, by folder.
AREAS = {
    "Pages (routes)": "src/routes",
    "Interface components": "src/components",
    "Logic and AI prompts": "src/lib",
    "Automated tests": "src/test",
    "Database migrations": "supabase/migrations",
}


def lines(path: pathlib.Path) -> int:
    try:
        return sum(1 for _ in path.open(encoding="utf-8", errors="ignore"))
    except OSError:
        return 0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("--git", default="git")
    ap.add_argument("--tests", type=int, default=None, help="total tests in the last full run")
    ap.add_argument("--passed", type=int, default=None, help="tests passing in the last full run")
    args = ap.parse_args()
    repo = pathlib.Path(args.repo)

    dates = subprocess.run([args.git, "-C", str(repo), "log", "--format=%ad", "--date=short"],
                           capture_output=True, text=True, check=True).stdout.split()
    days = sorted(dt.date.fromisoformat(d) for d in dates)
    weeks = collections.Counter(d - dt.timedelta(days=d.weekday()) for d in days)
    first_week = days[0] - dt.timedelta(days=days[0].weekday())
    week_list, w = [], first_week
    while w <= days[-1]:
        week_list.append({"week": w.isoformat(), "commits": weeks.get(w, 0)})
        w += dt.timedelta(days=7)

    areas = {}
    for name, folder in AREAS.items():
        files = [p for p in (repo / folder).rglob("*") if p.is_file() and p.suffix in {".ts", ".tsx", ".sql"}]
        areas[name] = {"files": len(files), "lines": sum(lines(p) for p in files)}

    routes = [p for p in (repo / "src/routes").rglob("*.tsx")]
    signed_in = [p for p in routes if "_authenticated" in p.parts]
    api = [p for p in (repo / "src/routes").rglob("*") if p.is_file() and "api" in p.parts]

    # Bilingual strings: every t("English", "Français") pair in the interface.
    pair = re.compile(r"\bt\(\s*[\"'`]")
    bilingual = sum(len(pair.findall(p.read_text(encoding="utf-8", errors="ignore")))
                    for p in (repo / "src").rglob("*.tsx"))

    tests_in_files = sum(len(re.findall(r"^\s*(?:it|test)\(", p.read_text(encoding="utf-8", errors="ignore"), re.M))
                         for p in (repo / "src/test").rglob("*.ts*"))

    prices = []
    price_line = re.compile(r'(\w+): \{ kind: "(\w+)", minutes: (\d+), cents: (\d+).*?en: "([^"]+)"')
    for m in price_line.finditer((repo / "src/lib/pricing.ts").read_text(encoding="utf-8")):
        prices.append({"id": m[1], "kind": m[2], "minutes": int(m[3]), "cad": int(m[4]) / 100, "name": m[5]})

    stats = {
        "generated": dt.date.today().isoformat(),
        "first_commit": days[0].isoformat(),
        "last_commit": days[-1].isoformat(),
        "commits": len(days),
        "weeks": week_list,
        "days": [{"day": (days[0] + dt.timedelta(days=i)).isoformat(),
                  "commits": collections.Counter(days)[days[0] + dt.timedelta(days=i)]}
                 for i in range((days[-1] - days[0]).days + 1)],
        "areas": areas,
        "pages": {"total": len(routes) - len(api), "signed_in": len(signed_in), "api": len(api)},
        "bilingual_strings": bilingual,
        "test_cases_in_files": tests_in_files,
        "test_run": {"total": args.tests, "passed": args.passed},
        "migrations": len(list((repo / "supabase/migrations").glob("*.sql"))),
        "prices": prices,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Wrote {OUT} · {stats['commits']} commits, {sum(a['lines'] for a in areas.values()):,} lines")


if __name__ == "__main__":
    main()
