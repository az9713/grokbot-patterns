# Build index.html from report.md (Grok Bot report) and implement.md (Section 2b).
# Usage: python build.py report.md index.html
# Both .md files are local only (see .gitignore); keep them next to this script.
import markdown, sys, re
src = open(sys.argv[1], encoding="utf-8").read()
# Claude Code's implementation guide goes after Section 2
imp = open(sys.argv[1].replace("report.md","implement.md"), encoding="utf-8").read()
src = src.replace("## 3. Anti-patterns", imp + chr(10) + "---" + chr(10)*2 + "## 3. Anti-patterns", 1)
# python-markdown needs a blank line before a list that follows a paragraph
src = re.sub(r'(?m)^(?!\s|- |\d+\. )([^\n]+)\n(- |\d+\. )', r'\1\n\n\2', src)
# python-markdown needs 4 spaces for a nested list item
src = re.sub(r'(?m)^  - ', '    - ', src)
# X8 has two URLs: link each to its own words
src = re.sub(r'(?m)^- (\[X8\]) (.*?) and the linked article (".*?"): (\S+) and (\S+)$', r'- \1 [\2](\4) and the linked article [\3](\5)', src)
# sources: "- [ID] Title: URL" -> "- [ID] [Title](URL)"
src = re.sub(r'(?m)^- (\[\w+\]) (.*): (https?://\S+)$', r'- \1 [\2](\3)', src)
body = markdown.markdown(src, extensions=["tables", "toc", "sane_lists"])
# ponytail: bare URLs stay text; the md has no link syntax
import re
body = re.sub(r'(?<![">])(https?://[^\s<)]+)', r'<a href="\1">\1</a>', body)
html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>grokbot-patterns</title>
<style>
body{{background:#0f172a;color:#e2e8f0;font:16px/1.6 system-ui,Segoe UI,sans-serif;margin:0}}
main{{max-width:960px;margin:0 auto;padding:2rem 1.25rem 4rem}}
h1,h2,h3{{color:#fb923c;line-height:1.25}} h2{{border-bottom:1px solid #334155;padding-bottom:.3rem;margin-top:2.5rem}}
h3{{color:#2dd4bf}} p,li{{color:#cbd5e1}} a{{color:#2dd4bf;word-break:break-word}}
code{{background:#1e293b;padding:.1em .35em;border-radius:4px}}
hr{{border:0;border-top:1px solid #334155;margin:2rem 0}}
.banner{{background:#1e293b;border:1px solid #334155;border-left:4px solid #fb923c;border-radius:8px;padding:1rem 1.25rem;margin-bottom:2rem}}
.banner strong{{color:#fb923c}}
.tw{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-size:.92rem;margin:1rem 0}}
th,td{{border:1px solid #334155;padding:.5rem .6rem;vertical-align:top;text-align:left}}
th{{background:#1e293b;color:#e2e8f0}} tr:nth-child(even) td{{background:#131c31}}
</style></head><body><main>
<div class="banner"><strong>About this report:</strong> This is a research report done by Grok Bot itself. Rex, a Grok Bot research Bot, wrote it at the request of Chief, the primary Grok Bot. A human did not write the research. The text below is the report as Grok Bot delivered it, with one exception: Section 2b, “How to implement each pattern”, was added later by Claude Code and is marked as such.</div>
{body.replace('<table>','<div class="tw"><table>').replace('</table>','</table></div>')}
</main></body></html>"""
# citation markers like [D1] link to their source item in Sources
html = re.sub(r'(?<!<li>)\[([DXTUA]\d+b?)\]', r'<a href="#src-\1">[\1]</a>', html)
html = re.sub(r'<li>\[([DXTUA]\d+b?)\]', r'<li id="src-\1">[\1]', html)
open(sys.argv[2], "w", encoding="utf-8").write(html)
