"""Build a report page (site/reports/<ID>.html) from a markdown file, using an existing report page's header as the template.

Usage: python3 report_page.py <ID> <markdown file> <template ID> [extra html appended after the body]
Example: python3 report_page.py E-322 /path/E322_report.md E-321 '<p><a href="../walkthrough/?m=1">Open module 1</a></p>'

Kept so report pages can be regenerated (gap found under OI-419, Q-0749: earlier pages were made by one-off commands).
The header is everything in the template page before its first <h1>; only the <title> is changed.
"""
import sys, os, markdown

def build(rid, md_path, tmpl_id, extra=""):
    here = os.path.dirname(os.path.abspath(__file__))
    rep = os.path.join(here, "site", "reports")
    t = open(os.path.join(rep, f"{tmpl_id}.html"), encoding="utf-8").read()
    head = t[:t.index("<h1>")]
    old = f"<title>{tmpl_id}</title>"
    if old not in head: sys.exit(f"template {tmpl_id} has no <title>{tmpl_id}</title>")
    head = head.replace(old, f"<title>{rid}</title>")
    body = markdown.markdown(open(md_path, encoding="utf-8").read(), extensions=["tables"])
    out = os.path.join(rep, f"{rid}.html")
    open(out, "w", encoding="utf-8").write(head + body + extra + "</body></html>")
    return out

if __name__ == "__main__":
    if len(sys.argv) < 4: sys.exit(__doc__)
    print(build(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else ""))
