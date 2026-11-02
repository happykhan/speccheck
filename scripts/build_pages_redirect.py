"""Preserve built assets while redirecting old GitHub Pages HTML paths."""

import html
import json
import pathlib
import sys

site = pathlib.Path(sys.argv[1])
base = sys.argv[2].rstrip("/") + "/"
prefix = "/" + sys.argv[3].strip("/") + "/"
for page in site.rglob("*.html"):
    target = base + page.relative_to(site).as_posix()
    page.write_text(
        '<!doctype html><meta charset="utf-8"><title>Documentation has moved</title>'
        + '<meta http-equiv="refresh" content="0;url='
        + html.escape(target, quote=True)
        + '">'
        + '<link rel="canonical" href="'
        + html.escape(target, quote=True)
        + '">'
        + '<p>Documentation has moved to <a href="'
        + html.escape(target, quote=True)
        + '">GitLab Pages</a>.</p>'
    )
# Unknown old deep links retain their path, query and fragment in a browser.
(site / "404.html").write_text(
    '<!doctype html><meta charset="utf-8"><title>Documentation has moved</title>'
    + "<script>const base="
    + json.dumps(base)
    + ";const prefix="
    + json.dumps(prefix)
    + ";let p=location.pathname;if(p.startsWith(prefix))p=p.slice(prefix.length);else p=p.replace(/^\\//,'');"
    + "location.replace(base+p+location.search+location.hash);</script>"
    + '<p>Documentation has moved to <a href="'
    + html.escape(base, quote=True)
    + '">GitLab Pages</a>.</p>'
)
