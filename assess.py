"""Tier suppliers, score a supplier security questionnaire and generate the assessment report.

Inputs : suppliers.csv                    supplier inventory with tiering criteria
         questionnaire.csv                questions, ISO 27001 / regulation references, weight 1-3
         responses/<supplier>.csv         answers, evidence status and assessor comments
         risks/<supplier>.csv             ISO 27005 risk register built from the findings (optional)
         pci/<supplier>_checks.csv        PCI DSS service provider checks (optional)
         pci/<supplier>_responsibilities.csv  PCI DSS responsibility matrix (optional)
Outputs: report/supplier_tiering.md
         report/<supplier>_assessment.md and .html
         report/<supplier>_risk_register.md
         report/<supplier>_pci.md

Standard library only. Usage: py assess.py [responses/clarivo-hr.csv] [--supplier "Clarivo HR"]
"""
import csv
import html
import sys
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).parent

# Points for an answer, depending on how well it is backed by evidence.
POINTS = {
    ("Yes", "Verified"): 1.0,
    ("Yes", "Declared"): 0.6,
    ("Partial", "Verified"): 0.5,
    ("Partial", "Declared"): 0.3,
}
SEVERITY_ORDER = {"High": 0, "Medium": 1, "Low": 2}
DEADLINE = {"High": "Before signature (fix or contract clause)", "Medium": "Within 90 days", "Low": "At next review"}
REVIEW = {
    1: "Full questionnaire, evidence review and session. Reassessed every year.",
    2: "Short questionnaire (weight 2-3 questions). Reassessed every 2 years.",
    3: "Standard security clauses in the contract. Checked at renewal.",
}


def read(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---------- 1. Tiering ----------

def tier(s):
    score = int(s["data_sensitivity"]) + int(s["access_level"]) + int(s["business_impact"])
    if s["critical_function"] == "Yes" or score >= 7:
        t = 1
    elif score >= 4:
        t = 2
    else:
        t = 3
    return score, t


def write_tiering(suppliers, path):
    lines = [
        "# Supplier tiering: Velmora Payments",
        "",
        "> Fictional companies and data, created for portfolio purposes only.",
        "",
        "Each criterion is scored 0-3. Tier 1 if the supplier supports a critical or important function "
        "(DORA) or scores 7 or more; Tier 2 from 4 to 6; Tier 3 up to 3. "
        "The account data column lists the providers that can affect card data (PCI DSS 12.8.1).",
        "",
        "| Supplier | Service | Data | Access | Impact | Critical function | Account data | Score | Tier | Status |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for s in suppliers:
        score, t = tier(s)
        lines.append(
            f"| {s['supplier']} | {s['service']} | {s['data_sensitivity']} | {s['access_level']} | "
            f"{s['business_impact']} | {s['critical_function']} | {s.get('account_data', '')} | {score} | {t} | {s['status']} |"
        )
    lines += ["", "## Assessment depth by tier", ""]
    lines += [f"- **Tier {t}:** {txt}" for t, txt in REVIEW.items()]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------- 2. Scoring ----------

ANSWERS = {"Yes", "Partial", "No", "N/A"}
EVIDENCE = {"Verified", "Declared", "None"}


def validate(questions, answers):
    """Stop on input errors instead of scoring them silently as 0."""
    errors = []
    q_ids = [q["id"] for q in questions]
    a_ids = [a["id"] for a in answers]
    for dup in {i for i in q_ids if q_ids.count(i) > 1}:
        errors.append(f"Duplicate question id {dup}")
    for dup in {i for i in a_ids if a_ids.count(i) > 1}:
        errors.append(f"Duplicate answer id {dup}")
    for q in questions:
        if q["weight"] not in {"1", "2", "3"}:
            errors.append(f"{q['id']}: weight must be 1, 2 or 3")
    for a in answers:
        if a["id"] not in q_ids:
            errors.append(f"{a['id']}: answer to an unknown question")
        if a["answer"] not in ANSWERS:
            errors.append(f"{a['id']}: answer must be one of {sorted(ANSWERS)}")
        if a["evidence_status"] not in EVIDENCE:
            errors.append(f"{a['id']}: evidence_status must be one of {sorted(EVIDENCE)}")
        if a["answer"] in {"Yes", "Partial"} and a["evidence_status"] == "None":
            errors.append(f"{a['id']}: a Yes or Partial answer needs Verified or Declared evidence")
    for i in set(q_ids) - set(a_ids):
        errors.append(f"Missing answer for {i}")
    if errors:
        raise SystemExit("Input errors:\n  " + "\n  ".join(sorted(errors)))


def score(questions, answers):
    validate(questions, answers)
    by_id = {a["id"]: a for a in answers}
    rows = []
    for q in questions:
        a = by_id[q["id"]]
        w = int(q["weight"])
        if a["answer"] == "N/A":
            pts, applicable = 0.0, False
        else:
            pts, applicable = POINTS.get((a["answer"], a["evidence_status"]), 0.0), True
        risk = w * (1 - pts) if applicable else 0
        sev = "High" if risk >= 1.5 else "Medium" if risk >= 0.6 else "Low" if risk > 0 else ""
        rows.append({**q, **a, "weight": w, "points": pts, "applicable": applicable, "risk": risk, "severity": sev})
    return rows


def pct(items):
    total = sum(r["weight"] for r in items if r["applicable"])
    got = sum(r["weight"] * r["points"] for r in items if r["applicable"])
    return 100 * got / total if total else 0


def domains(rows):
    d = OrderedDict()
    for r in rows:
        d.setdefault(r["domain"], []).append(r)
    return [(name, pct(items), sum(1 for i in items if i["severity"])) for name, items in d.items()]


def decision(rows, overall):
    blocking = [r for r in rows if r["weight"] == 3 and r["answer"] == "No"]
    highs = [r for r in rows if r["severity"] == "High"]
    if blocking or overall < 60:
        return "Not approved", "A critical requirement is missing or the score is below 60%. Escalate to the risk owner."
    if highs or overall < 80:
        return ("Approved with conditions",
                "High findings must be fixed or written into the contract before signature. "
                "Medium findings go into a remediation plan with dated commitments.")
    return "Approved", "No blocking or high findings. Follow the review cycle of the tier."


# ---------- 3. Reports ----------

def findings(rows):
    f = [r for r in rows if r["severity"]]
    return sorted(f, key=lambda r: (SEVERITY_ORDER[r["severity"]], -r["risk"], r["id"]))


def write_markdown(name, tier_no, rows, overall, verdict, path):
    dec, why = verdict
    fs = findings(rows)
    count = {s: sum(1 for r in fs if r["severity"] == s) for s in SEVERITY_ORDER}
    declared = sum(1 for r in rows if r["evidence_status"] == "Declared")
    lines = [
        f"# Third-party security assessment: {name}",
        "",
        "> Fictional companies and data, created for portfolio purposes only.",
        "",
        f"**Client:** Velmora Payments · **Tier:** {tier_no} · **Questions:** {len(rows)}  ",
        f"**Weighted score:** {overall:.0f}%  ",
        f"**Findings:** {count['High']} high, {count['Medium']} medium, {count['Low']} low  ",
        f"**Answers backed only by the supplier's word:** {declared}  ",
        f"**Decision:** {dec}. {why}",
        "",
        "## Score by domain",
        "",
        "| Domain | Score | Findings |",
        "|---|---|---|",
    ]
    lines += [f"| {d} | {p:.0f}% | {n} |" for d, p, n in domains(rows)]
    lines += [
        "",
        "## Findings and action plan",
        "",
        "| # | Severity | Question | Finding | Required action | Deadline | References |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in fs:
        ref = "; ".join(x for x in (r["iso27001_ref"], r["regulation_ref"]) if x)
        lines.append(
            f"| {r['id']} | {r['severity']} | {r['question']} | {r['assessor_comment'] or '-'} | "
            f"{r['required_action'] or '-'} | {DEADLINE[r['severity']]} | {ref} |"
        )
    lines += [
        "",
        "## All answers",
        "",
        "| # | Weight | Answer | Evidence | Evidence reviewed |",
        "|---|---|---|---|---|",
    ]
    lines += [
        f"| {r['id']} | {r['weight']} | {r['answer']} | {r['evidence_status']} | {r['evidence_reviewed'] or '-'} |"
        for r in rows
    ]
    lines += [
        "",
        "## Scoring rules",
        "",
        "- Yes with verified evidence = 100% of the weight; Yes declared only = 60%; "
        "Partial verified = 50%; Partial declared = 30%; No = 0.",
        "- Risk = weight × missing points. High from 1.5, Medium from 0.6, Low below.",
        "- A weight-3 question answered No blocks approval.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_html(name, tier_no, rows, overall, verdict, path):
    e = html.escape
    dec, why = verdict
    bars = "".join(
        f"<tr><td>{e(d)}</td><td><div class='bar'><i style='width:{p:.0f}%'></i></div></td>"
        f"<td class='num'>{p:.0f}%</td><td class='num'>{n}</td></tr>\n"
        for d, p, n in domains(rows)
    )
    items = "".join(
        f"<tr><td class='ref'>{e(r['id'])}</td><td class='{r['severity']}'>{r['severity']}</td>"
        f"<td>{e(r['assessor_comment'])}</td><td>{e(r['required_action'])}</td><td>{DEADLINE[r['severity']]}</td></tr>\n"
        for r in findings(rows)
    )
    high = sum(1 for r in rows if r["severity"] == "High")
    declared = sum(1 for r in rows if r["evidence_status"] == "Declared")
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Third-party assessment: {e(name)}</title>
<style>
:root{{color-scheme:light;--text:#16201d;--second:#4a5652;--muted:#63706b;--line:#dfe3e0;--accent:#0f766e;--high:#b3261e;--medium:#8a5300}}
*{{box-sizing:border-box}}body{{margin:0;background:#f6f7f4;color:var(--text);font:15px/22px system-ui,"Segoe UI",Roboto,sans-serif}}
main{{max-width:1040px;margin:0 auto;padding:56px 32px 80px}}h1,h2,p{{margin:0}}h1{{font-size:32px;line-height:38px;font-weight:600;letter-spacing:-.01em}}
h2{{font-size:20px;line-height:28px;font-weight:600;margin:56px 0 4px}}.note{{color:var(--muted);font-size:14px}}
.sum{{display:grid;grid-template-columns:auto 1fr;gap:8px 40px;align-items:center;margin-top:32px;padding:24px 0;border:solid var(--line);border-width:1px 0}}
.big{{font-size:48px;line-height:52px;font-weight:600;font-variant-numeric:tabular-nums}}.big small{{font-size:20px;color:var(--muted);font-weight:400}}
.sum b{{font-weight:600}}.sum p{{color:var(--second);max-width:60ch}}.facts{{color:var(--muted);margin-top:16px}}
table{{width:100%;border-collapse:collapse;margin-top:16px;font-variant-numeric:tabular-nums}}
th{{font-weight:400;font-size:14px;color:var(--muted)}}td,th{{border-bottom:1px solid var(--line);padding:10px 24px 10px 0;text-align:left;vertical-align:top}}td:last-child,th:last-child{{padding-right:0}}
.num{{white-space:nowrap;text-align:right}}.ref{{font:13px/22px ui-monospace,"Cascadia Code",Consolas,monospace;color:var(--second)}}
.bar{{position:relative;height:8px;margin-top:7px;min-width:140px;background:#e4e8e5;border-radius:4px}}.bar i{{position:absolute;inset:0 auto 0 0;background:var(--accent);border-radius:4px}}
.bar u{{position:absolute;top:-4px;width:2px;height:16px;background:var(--text)}}
.High{{color:var(--high);font-weight:600}}.Medium{{color:var(--medium);font-weight:600}}.Low{{color:var(--second)}}
@media(max-width:640px){{main{{padding:32px 16px}}h1{{font-size:26px;line-height:32px}}.sum{{grid-template-columns:1fr}}.scroll{{overflow-x:auto}}.scroll table{{min-width:640px}}.bar{{min-width:88px}}td,th{{padding-right:16px}}}}
@media print{{body{{background:#fff}}main{{padding:0;max-width:none}}tr{{break-inside:avoid}}.bar,.bar i,.bar u{{print-color-adjust:exact}}}}
</style></head><body><main>
<h1>Third-party security assessment: {e(name)}</h1>
<p class="note">Client: Velmora Payments. Companies and data are fictional, created for a portfolio.</p>
<div class="sum"><div class="big">{overall:.0f}%</div>
<p><b>{e(dec)}</b><br>{e(why)}</p></div>
<p class="facts">Tier {tier_no} supplier, {high} high findings, {declared} answers declared without evidence</p>
<h2>Score by domain</h2>
<table><tr><th>Domain</th><th style="width:45%"></th><th class="num">Score</th><th class="num">Findings</th></tr>
{bars}</table>
<h2>Action plan</h2>
<div class="scroll"><table><tr><th>#</th><th>Severity</th><th>Finding</th><th>Required action</th><th>Deadline</th></tr>
{items}</table></div>
</main></body></html>
"""
    path.write_text(doc, encoding="utf-8")


# ---------- 4. ISO 27005 risk register ----------

LIKELIHOOD = {1: "Unlikely", 2: "Possible", 3: "Likely", 4: "Almost certain"}
IMPACT = {1: "Minor", 2: "Significant", 3: "Serious", 4: "Critical"}
OPTIONS = {"Modification", "Retention", "Avoidance", "Sharing"}


def level(likelihood, impact):
    v = likelihood * impact
    return "Critical" if v >= 12 else "High" if v >= 8 else "Medium" if v >= 4 else "Low"


def load_risks(path, questions):
    """Read the register and check it against the risk criteria."""
    risks, errors = read(path), []
    q_ids = {q["id"] for q in questions}
    for r in risks:
        for k in ("likelihood", "impact", "residual_likelihood", "residual_impact"):
            if r[k] not in {"1", "2", "3", "4"}:
                errors.append(f"{r['risk_id']}: {k} must be 1 to 4")
                r[k] = "1"
            r[k] = int(r[k])
        for f in r["linked_findings"].split("; "):
            if f not in q_ids:
                errors.append(f"{r['risk_id']}: unknown finding {f}")
        for o in r["treatment_option"].split("; "):
            if o not in OPTIONS:
                errors.append(f"{r['risk_id']}: treatment option must be one of {sorted(OPTIONS)}")
        if r["residual_likelihood"] > r["likelihood"] or r["residual_impact"] > r["impact"]:
            errors.append(f"{r['risk_id']}: residual risk cannot be higher than the initial risk")
        r["level"] = level(r["likelihood"], r["impact"])
        r["residual_level"] = level(r["residual_likelihood"], r["residual_impact"])
        if r["residual_level"] in {"High", "Critical"}:
            errors.append(f"{r['risk_id']}: residual risk is {r['residual_level']}, treatment is not enough")
        if r["residual_level"] == "Medium" and r["acceptance"] != "Accepted":
            errors.append(f"{r['risk_id']}: a Medium residual risk needs the risk owner's acceptance")
    if errors:
        raise SystemExit("Risk register errors:\n  " + "\n  ".join(errors))
    return risks


def heatmap(risks, lk, ik):
    head = "| Impact \\ Likelihood | " + " | ".join(f"{i} {LIKELIHOOD[i]}" for i in range(1, 5)) + " |"
    lines = [head, "|---|---|---|---|---|"]
    for imp in range(4, 0, -1):
        cells = [", ".join(r["risk_id"] for r in risks if r[lk] == lik and r[ik] == imp) or " "
                 for lik in range(1, 5)]
        lines.append(f"| {imp} {IMPACT[imp]} | " + " | ".join(cells) + " |")
    return lines


def write_risks(name, risks, rows, path):
    linked = {f for r in risks for f in r["linked_findings"].split("; ")}
    uncovered = [r["id"] for r in rows if r["severity"] in {"High", "Medium"} and r["id"] not in linked]
    lines = [
        f"# Supplier risk register: {name}",
        "",
        "> Fictional companies and data, created for portfolio purposes only.",
        "",
        "Risks built from the assessment findings and analysed with the ISO/IEC 27005:2022 process: "
        "identification, analysis (likelihood × impact on a 1 to 4 scale), evaluation against the risk "
        "criteria, then treatment and acceptance.",
        "",
        "**Risk criteria:** Low (1-3) is accepted. Medium (4-6) is accepted only with the risk owner's "
        "signed acceptance and a review date. High (8-9) and Critical (12-16) must be treated before signature.",
        "",
        "## Register",
        "",
        "| ID | Scenario | Findings | Initial | Treatment | Residual | Owner | Acceptance |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in risks:
        lines.append(
            f"| {r['risk_id']} | {r['scenario']} | {r['linked_findings']} | "
            f"{r['level']} ({r['likelihood']}×{r['impact']}) | {r['treatment_option']}: {r['treatment']} | "
            f"{r['residual_level']} ({r['residual_likelihood']}×{r['residual_impact']}) | {r['risk_owner']} | {r['acceptance']} |"
        )
    lines += ["", "## Before treatment", ""] + heatmap(risks, "likelihood", "impact")
    lines += ["", "## After treatment", ""] + heatmap(risks, "residual_likelihood", "residual_impact")
    lines += ["", "## Coverage", ""]
    lines.append("Every high and medium finding is linked to a risk." if not uncovered
                 else "High or medium findings not yet in the register: " + ", ".join(uncovered) + ".")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------- 5. PCI DSS service provider check ----------

RESULTS = {"Met", "Partial", "Not met"}


def write_pci(name, checks, matrix, path):
    for c in checks:
        if c["result"] not in RESULTS:
            raise SystemExit(f"{c['id']}: result must be one of {sorted(RESULTS)}")
    count = {k: sum(1 for c in checks if c["result"] == k) for k in ("Met", "Partial", "Not met")}
    lines = [
        f"# PCI DSS service provider check: {name}",
        "",
        "> Fictional companies and data, created for portfolio purposes only.",
        "",
        f"Velmora stores and processes card data on {name}'s platform, so {name} is a third-party service "
        "provider under PCI DSS v4.0.1. Velmora checks it against requirement 12.8 (managing service providers), "
        "reviews its Attestation of Compliance (AOC) and agrees who owns each PCI DSS requirement.",
        "",
        f"**Result:** {count['Met']} met, {count['Partial']} partial, {count['Not met']} not met.",
        "",
        "## Checks",
        "",
        "| # | Requirement | Check | Result | Evidence | Comment | Action | Owner |",
        "|---|---|---|---|---|---|---|---|",
    ]
    lines += [
        f"| {c['id']} | {c['pci_requirement']} | {c['check']} | {c['result']} | {c['evidence_reviewed'] or '-'} | "
        f"{c['comment'] or '-'} | {c['required_action'] or '-'} | {c['owner']} |"
        for c in checks
    ]
    lines += [
        "",
        "## Responsibility matrix (PCI DSS 12.8.5)",
        "",
        f"| Req. | Title | {name} | Velmora | How it is split |",
        "|---|---|---|---|---|",
    ]
    lines += [f"| {m['requirement']} | {m['title']} | {m['provider']} | {m['velmora']} | {m['notes']} |" for m in matrix]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    args = sys.argv[1:]
    resp = Path(args[0]) if args and not args[0].startswith("--") else ROOT / "responses" / "clarivo-hr.csv"
    name = args[args.index("--supplier") + 1] if "--supplier" in args else "Clarivo HR"
    out = ROOT / "report"
    out.mkdir(exist_ok=True)

    suppliers = read(ROOT / "suppliers.csv")
    write_tiering(suppliers, out / "supplier_tiering.md")
    match = [s for s in suppliers if s["supplier"] == name]
    tier_no = tier(match[0])[1] if match else "?"

    questions = read(ROOT / "questionnaire.csv")
    rows = score(questions, read(resp))
    overall = pct(rows)
    verdict = decision(rows, overall)
    slug = resp.stem
    write_markdown(name, tier_no, rows, overall, verdict, out / f"{slug}_assessment.md")
    write_html(name, tier_no, rows, overall, verdict, out / f"{slug}_assessment.html")
    print(f"{name}: tier {tier_no}, score {overall:.0f}%, {verdict[0]}")

    risk_file = ROOT / "risks" / f"{slug}.csv"
    if risk_file.exists():
        risks = load_risks(risk_file, questions)
        write_risks(name, risks, rows, out / f"{slug}_risk_register.md")
        print(f"{name}: {len(risks)} risks, residual " +
              ", ".join(f"{sum(1 for r in risks if r['residual_level'] == l)} {l.lower()}" for l in ("Medium", "Low")))

    for checks_file in sorted((ROOT / "pci").glob("*_checks.csv")):
        pslug = checks_file.stem.replace("_checks", "")
        pname = next((s["supplier"] for s in suppliers if s["supplier"].lower().replace(" ", "-") == pslug), pslug)
        matrix = read(ROOT / "pci" / f"{pslug}_responsibilities.csv")
        write_pci(pname, read(checks_file), matrix, out / f"{pslug}_pci.md")
        print(f"{pname}: PCI DSS check written")


if __name__ == "__main__":
    main()
