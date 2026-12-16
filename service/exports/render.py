from pathlib import Path

TEMPLATES = Path(__file__).resolve().parents[2] / "templates"


def render_summary(rows, date):
    template = (TEMPLATES / "summary.html").read_text(encoding="utf-8")
    return template.replace("{{count}}", str(len(rows))).replace("{{date}}", date)


def render_report(rows):
    template = (TEMPLATES / "report.html").read_text(encoding="utf-8")
    body = "\n".join(f"<tr><td>{r['id']}</td><td>{r['title']}</td></tr>" for r in rows)
    return template.replace("{{rows}}", body)
