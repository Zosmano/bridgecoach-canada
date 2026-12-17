"""Draw the BridgeCoach Canada case-study dashboards from data/project_stats.json.

    python tools/build_dashboards.py

Writes six 16:9 pages (PNG, 200 dpi) and one combined PDF to docs/dashboards/.
"""
from __future__ import annotations

import json
import pathlib

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "dashboards"
S = json.loads((ROOT / "data" / "project_stats.json").read_text(encoding="utf-8"))

TEAL, DEEP, AMBER, MINT, INK, MUTED, BG, LINE = "#0c565f", "#083c42", "#f0a93b", "#d9ece9", "#16302f", "#5d7472", "#f4f8f7", "#c9dbd8"
plt.rcParams.update({"font.family": ["Segoe UI", "DejaVu Sans"], "text.color": INK, "axes.edgecolor": LINE,
                     "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False,
                     "axes.spines.right": False})
FOOT = "BridgeCoach Canada · www.bridgecoachcanada.com · Designed and built by Osman Zakaria, PMP"


def page(title: str, sub: str, n: int):
    fig = plt.figure(figsize=(16, 9), facecolor=BG)
    fig.add_artist(plt.Rectangle((0, 0.885), 1, 0.115, transform=fig.transFigure, color=TEAL, zorder=-1))
    fig.text(0.035, 0.945, title, fontsize=26, fontweight="bold", color="white", va="center")
    fig.text(0.035, 0.902, sub, fontsize=12.5, color="#cfe6e3", va="center")
    fig.text(0.965, 0.945, f"{n} / 6", fontsize=13, color=AMBER, ha="right", va="center", fontweight="bold")
    fig.text(0.035, 0.025, FOOT, fontsize=9.5, color=MUTED)
    fig.text(0.965, 0.025, f"Data: build statistics to {S['last_commit']}", fontsize=9.5, color=MUTED, ha="right")
    return fig


def box(fig, x, y, w, h, head, body="", fill="white", edge=LINE, hc=TEAL, size=13):
    fig.add_artist(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.004,rounding_size=0.012",
                                  transform=fig.transFigure, fc=fill, ec=edge, lw=1.2))
    fig.text(x + 0.012, y + h - 0.028, head, fontsize=size, fontweight="bold", color=hc, va="top")
    if body:
        fig.text(x + 0.012, y + h - 0.028 - size * 0.0042, body, fontsize=10.5, color=INK, va="top", linespacing=1.45)


def arrow(fig, a, b, color=TEAL):
    fig.add_artist(FancyArrowPatch(a, b, transform=fig.transFigure, arrowstyle="-|>", mutation_scale=16, color=color, lw=1.6))


def kpi(fig, x, y, value, label):
    box(fig, x, y, 0.205, 0.17, "")
    fig.text(x + 0.014, y + 0.105, value, fontsize=30, fontweight="bold", color=TEAL, va="center")
    fig.text(x + 0.014, y + 0.045, label, fontsize=11, color=MUTED, va="center", wrap=True)


def p1_overview():
    fig = page("BridgeCoach Canada", "AI career coaching that turns newcomers' overseas experience into Canadian résumés and interview answers", 1)
    lines = sum(a["lines"] for a in S["areas"].values())
    days = len(S["days"])
    t = S["test_run"]
    tiles = [(f"{S['commits']}", f"commits in {days} days of build"),
             (f"{lines:,}", "lines of TypeScript and SQL"),
             (f"{t['passed']}", f"automated tests, all passing\n(+{t['total'] - t['passed']} live-database checks)"),
             (f"{S['pages']['total']}", f"pages ({S['pages']['signed_in']} for signed-in users)"),
             (f"{S['bilingual_strings']:,}", "English / French interface strings"),
             (f"{len(S['prices'])}", "products in the CAD price list")]
    for i, (v, l) in enumerate(tiles):
        kpi(fig, 0.035 + (i % 3) * 0.218, 0.62 - (i // 3) * 0.195, v, l)
    box(fig, 0.705, 0.235, 0.26, 0.555, "The problem",
        "Skilled newcomers to Canada often have\nyears of experience that Canadian\nemployers can't see: unfamiliar\nemployers, overseas job titles, a\nrésumé format that doesn't fit, and\ninterview answers that undersell them.\n\nBridgeCoach turns that experience into\na tailored Canadian résumé, cover\nletter and practised interview answers,\nin English, French or the applicant's\nown language.")
    box(fig, 0.035, 0.08, 0.64, 0.135, "What I did",
        "Product owner, designer and builder: market research, pricing, a bilingual interface, the AI prompts and their safety\nrules, the fit-score model, payments, privacy and accessibility, and the testing behind each release.",
        fill=MINT, edge=MINT)
    box(fig, 0.705, 0.08, 0.26, 0.135, "Status", "Live at www.bridgecoachcanada.com,\nwith paid plans in Canadian dollars.", fill=MINT, edge=MINT)
    return fig


def p2_journey():
    fig = page("The applicant journey", "Six guided steps, each saving to the next, plus free tools and a live job board", 2)
    steps = [("1  Your details", "Résumé or notes in any\nformat, and the job\nposting they want"),
             ("2  Bridge report", "Canadian fit score,\nkeywords shown or missing,\nstronger bullet points"),
             ("3  Résumé", "Tailored Canadian résumé\nand cover letter, Word\nand PDF, 15 designs"),
             ("4  Interview", "AI recruiter by text,\nvoice or video, with\nscored feedback"),
             ("5  Answer bank", "Practised answers\nkept and reused, in\nthe applicant's words"),
             ("6  Interview Day sheet", "One page to read\nbefore walking in")]
    w, gap = 0.142, 0.0175
    for i, (h, b) in enumerate(steps):
        x = 0.035 + i * (w + gap)
        box(fig, x, 0.5, w, 0.3, h, b, size=13.5)
        if i < len(steps) - 1:
            arrow(fig, (x + w + 0.002, 0.65), (x + w + gap - 0.002, 0.65))
    box(fig, 0.035, 0.1, 0.29, 0.33, "Job board",
        "Daily discovery of real Canadian postings\nwith stated pay, requirements, NOC codes\nand direct links. One click sends a posting\nto the Bridge report.", fill=MINT, edge=MINT)
    box(fig, 0.345, 0.1, 0.29, 0.33, "Free tools",
        "Take-home pay and rent in all 13 provinces\nand territories, salary check against official\nwages, credential recognition, licensing,\nCanadian résumé and interview guides.", fill=MINT, edge=MINT)
    box(fig, 0.655, 0.1, 0.31, 0.33, "Built for trust",
        "Every fact comes from the applicant: missing\ndetails become fill-in prompts, never invented.\nCareer coaching only, no legal or immigration\nadvice. No job is promised. Practice\ninterviewers are clearly labelled as AI.", fill=MINT, edge=MINT)
    return fig


def fit(base, applied, total, covered):
    return base + round((100 - base) * (0.45 * applied / total + 0.55 * covered))


def p3_fit():
    fig = page("How the fit score moves", "A transparent rubric: the score rises as bullets are applied and missing keywords are confirmed", 3)
    ax = fig.add_axes([0.06, 0.18, 0.52, 0.62])
    base, total, kws = 62, 6, 10
    for applied, colour, label in [(0, LINE, "No bullets applied"), (3, "#5aa59d", "3 of 6 bullets applied"), (6, TEAL, "All 6 bullets applied")]:
        ys = [fit(base, applied, total, k / kws) for k in range(kws + 1)]
        ax.plot(range(kws + 1), ys, marker="o", color=colour, lw=2.6, label=label)
        ax.text(kws + 0.2, ys[-1], f"{ys[-1]}", color=colour, fontsize=12, fontweight="bold", va="center")
    ax.axhline(base, color=AMBER, ls="--", lw=1.4)
    ax.text(0.1, base + 1, f"Starting score {base}", color="#b07414", fontsize=11)
    ax.set_xlabel("Missing keywords confirmed by the applicant (of 10)", fontsize=12)
    ax.set_ylabel("Canadian fit score", fontsize=12)
    ax.set_ylim(55, 103)
    ax.set_xticks(range(kws + 1))
    ax.legend(frameon=False, fontsize=11, loc="upper left")
    ax.set_facecolor(BG)
    fig.text(0.06, 0.07, "Illustrative example: a starting score of 62 with 6 suggested bullets and 10 missing keywords.", fontsize=10, color=MUTED)
    box(fig, 0.63, 0.47, 0.335, 0.33, "The rubric",
        "score = start + (100 − start) ×\n      (0.45 × bullets applied ÷ bullets suggested\n      + 0.55 × keyword coverage)\n\nKeyword coverage: shown = 1, partly shown = ½,\nmissing = 0. A keyword the applicant ticks\nas real experience counts as shown.")
    box(fig, 0.63, 0.12, 0.335, 0.31, "Why it matters",
        "Ticking a keyword updates the score at once,\nwith no wait and no AI cost. The ticked\nkeywords then flow into the next résumé:\ncore skills, summary or the right job bullet,\nwith no invented facts.", fill=MINT, edge=MINT)
    return fig


def p4_architecture():
    fig = page("Architecture", "A full-stack TypeScript web app, installable on phones and desktops", 4)
    box(fig, 0.035, 0.6, 0.27, 0.2, "Browser and installed app",
        "React, TanStack Router, Tailwind\nEnglish / French, plus explanations\nin 80+ languages; installable PWA", size=13)
    box(fig, 0.365, 0.6, 0.27, 0.2, "Server functions",
        "TanStack Start on the edge\nTyped inputs checked with Zod\nOwner-only admin pages", size=13)
    box(fig, 0.695, 0.6, 0.27, 0.2, "AI layer",
        "OpenAI models with written rules:\nground every fact, mark gaps,\nno legal or immigration advice", size=13)
    box(fig, 0.035, 0.3, 0.27, 0.2, "Documents",
        "Word (docx) and PDF built in the\nbrowser; 15 résumé designs;\nATS-friendly, no layout tables", size=13)
    box(fig, 0.365, 0.3, 0.27, 0.2, "Data and accounts",
        "Supabase Postgres and sign-in;\neach account sees only its own\nwork; migrations in version control", size=13)
    box(fig, 0.695, 0.3, 0.27, 0.2, "Payments and jobs",
        "Stripe and PayPal in CAD; daily\ndiscovery of Canadian postings\nwith signed scheduled calls", size=13)
    for a, b in [((0.307, 0.7), (0.363, 0.7)), ((0.637, 0.7), (0.693, 0.7)), ((0.5, 0.598), (0.5, 0.502)),
                 ((0.42, 0.598), (0.2, 0.502)), ((0.58, 0.598), (0.8, 0.502))]:
        arrow(fig, a, b)
    box(fig, 0.035, 0.08, 0.93, 0.15, "Engineering practice",
        f"{S['test_run']['passed']} automated tests, all passing (Vitest and Testing Library) · strict TypeScript checks on every change · {S['migrations']} versioned database migrations · secrets only in the host's\nsecret store · personal data kept to what coaching needs · accessible labels, keyboard focus and reduced-motion support.", fill=MINT, edge=MINT)
    return fig


def p5_build():
    fig = page("Build velocity and codebase", f"{S['commits']} commits from {S['first_commit']} to {S['last_commit']}", 5)
    ax = fig.add_axes([0.06, 0.15, 0.53, 0.64])
    days = S["days"]
    xs = range(len(days))
    ax.bar(xs, [d["commits"] for d in days], color=TEAL, width=0.75, label="Commits per day")
    ax.set_ylabel("Commits per day", fontsize=12)
    ax.set_xticks(list(xs)[::3], [d["day"][5:] for d in days][::3], fontsize=10)
    ax.set_facecolor(BG)
    ax2 = ax.twinx()
    run, cum = 0, []
    for d in days:
        run += d["commits"]
        cum.append(run)
    ax2.plot(xs, cum, color=AMBER, lw=2.6, label="Cumulative")
    ax2.set_ylabel("Cumulative commits", fontsize=12, color="#b07414")
    ax2.spines["right"].set_visible(True)
    ax.legend(frameon=False, loc="upper left", fontsize=11)
    ax2.legend(frameon=False, loc="upper left", bbox_to_anchor=(0, 0.93), fontsize=11)
    ax3 = fig.add_axes([0.72, 0.42, 0.245, 0.37])
    areas = sorted(S["areas"].items(), key=lambda kv: kv[1]["lines"])
    ax3.barh([k for k, _ in areas], [v["lines"] for _, v in areas], color=[LINE, "#9cc7c1", "#5aa59d", TEAL, DEEP][-len(areas):])
    for i, (_, v) in enumerate(areas):
        ax3.text(v["lines"] + 150, i, f"{v['lines']:,}", va="center", fontsize=10.5)
    ax3.set_title("Lines of code by area", fontsize=13, loc="left", color=TEAL, fontweight="bold")
    ax3.set_xticks([])
    ax3.spines["bottom"].set_visible(False)
    ax3.set_facecolor(BG)
    t = S["test_run"]
    box(fig, 0.65, 0.12, 0.315, 0.22, "Quality",
        f"All {t['passed']} automated tests pass in the latest\nfull run. {t['total'] - t['passed']} more security checks run only\nagainst the live database. Strict type\nchecks run before every commit.", fill=MINT, edge=MINT)
    return fig


def p6_pricing():
    fig = page("Business model", "Free core coaching; pay per session or by plan, in Canadian dollars", 6)
    ax = fig.add_axes([0.25, 0.12, 0.4, 0.68])
    order = {"plan": "Plans", "simulator": "Interview Simulator", "voice": "Live Recruiter Call", "video": "Video Interview Studio", "templates": "Résumé designs"}
    colours = {"plan": TEAL, "simulator": "#5aa59d", "voice": AMBER, "video": "#c97c12", "templates": "#9cc7c1"}
    items = sorted(S["prices"], key=lambda p: (list(order).index(p["kind"]) if p["kind"] in order else 9, p["cad"]), reverse=True)
    ax.barh(range(len(items)), [p["cad"] for p in items], color=[colours.get(p["kind"], LINE) for p in items])
    ax.set_yticks(range(len(items)), [p["name"].replace("BridgeCoach ", "") for p in items], fontsize=9.5)
    for i, p in enumerate(items):
        ax.text(p["cad"] + 0.4, i, f"${p['cad']:.2f}", va="center", fontsize=9.5)
    ax.set_xlabel("Price (CAD)", fontsize=12)
    ax.set_facecolor(BG)
    box(fig, 0.71, 0.5, 0.255, 0.3, "Pricing choices",
        "The core journey is free, so cost\nis never a barrier to a first try.\nSessions are bought by the minute;\nplans and a 3-month pass suit an\nactive job search. Unused sessions\nare given back if they can't start.")
    box(fig, 0.71, 0.12, 0.255, 0.33, "Cost control",
        "Instant calculations (like the fit\nscore) run in the browser instead\nof calling the AI again, so each\nclick costs nothing to serve.", fill=MINT, edge=MINT)
    return fig


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pages = [("P1_overview", p1_overview), ("P2_applicant_journey", p2_journey), ("P3_fit_score", p3_fit),
             ("P4_architecture", p4_architecture), ("P5_build_and_codebase", p5_build), ("P6_business_model", p6_pricing)]
    with PdfPages(OUT / "bridgecoach_case_study.pdf") as pdf:
        for name, draw in pages:
            fig = draw()
            fig.savefig(OUT / f"{name}.png", dpi=200, facecolor=BG)
            pdf.savefig(fig, facecolor=BG)
            plt.close(fig)
            print("wrote", name)


if __name__ == "__main__":
    main()
