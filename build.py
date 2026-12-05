"""Build index.html from template.html and the head lines below. The page shows nothing from data/figures.json: its
figures were removed on 2026-11-14. The build still refuses if figures.json's sha differs from the one data/MANIFEST
records. The sha is taken with CRLF line ends read as LF, so a checkout with either line ending gives the same value.
    python build.py            -> index.html (full document, for GitHub Pages)
    python build.py --check    -> writes nothing; exit 1 unless the committed index.html, with CRLF line ends
                                  read as LF, is the page this script makes
    python build.py --artifact PATH -> body-only copy for a claude.ai artifact preview
"""
import hashlib, json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
fig = open(os.path.join(H, "data", "figures.json"), "rb").read()
man = open(os.path.join(H, "data", "MANIFEST"), encoding="utf-8").read()
want = [l.split()[-1] for l in man.splitlines() if l.startswith("figures.json")][0]
got = hashlib.sha256(fig.replace(b"\r\n", b"\n")).hexdigest()[:12]
if got != want:
    sys.exit(f"REFUSE: data/figures.json sha {got} != MANIFEST {want}")
data = json.loads(fig)
files = data["files"]["ll"]
w_files = {"ownrun": "ownrun " + files["ownrun/summary.json"], "llama": "ownrun_llama " + files["ownrun_llama/summary_home.json"],
           "smollm3": "ownrun_smollm3 " + files["ownrun_smollm3/summary.json"]}
tpl = open(os.path.join(H, "template.html"), encoding="utf-8").read()
body = tpl.replace("/*__DATA__*/", "const DATA = " + json.dumps(data) + "; const W_FILES = " + json.dumps(w_files) + ";")

if len(sys.argv) > 2 and sys.argv[1] == "--artifact":
    art = body.replace("<!--HEAD-->\n", "").replace("<!--/HEAD-->\n", "").replace(
        "<!--ARTIFACT-META-->", '<meta name="claude:viewport-fit-sides" content="cover">')
    open(sys.argv[2], "w", encoding="utf-8", newline="\n").write(art)
    print("artifact copy", len(art), "bytes ->", sys.argv[2])
else:
    head = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<meta name="description" content="What a reused KV cache does to the model that reads it, across agent handoffs and policy updates.">\n')
    page = body.replace("<!--HEAD-->\n", head).replace("<!--ARTIFACT-META-->\n", "").replace("<!--/HEAD-->\n", "</head>\n<body>\n") + "</body>\n</html>\n"
    out = os.path.join(H, "index.html")
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        have = open(out, "rb").read().replace(b"\r\n", b"\n") if os.path.isfile(out) else None
        if have != page.encode("utf-8"):
            sys.exit("REFUSE: index.html is not what build.py makes")
        print("index.html is what build.py makes")
    else:
        open(out, "w", encoding="utf-8", newline="\n").write(page)
        print("index.html", len(page), "bytes; figures.json", got)
