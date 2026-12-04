"""MkDocs hooks: every Mermaid diagram gets a full-size view, a .mmd file and a copyable source block."""
import html, os, re

DIAGRAMS = {}
PAGE = """<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>%s</title>
<style>body{margin:1rem;font-family:sans-serif}.mermaid svg{max-width:none!important;height:auto}</style>
<p><a href="%s.mmd" download>Download the Mermaid file</a></p>
<pre class="mermaid">%s</pre>
<script type="module">import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";mermaid.initialize({startOnLoad:true,flowchart:{useMaxWidth:false}});</script>
"""


def expand(markdown, slug, rel):
    """Returns (markdown with links and source under each top-level mermaid block, {name: source})."""
    found = {}
    def one(m):
        name = "%s-%d" % (slug, len(found) + 1)
        found[name] = m.group(1)
        src = "".join("    " + l + "\n" if l else "\n" for l in m.group(1).split("\n")).rstrip("\n")
        return ('%s\n\n<p><a href="%sdiagrams/%s.html" target="_blank">View large</a> · '
                '<a href="%sdiagrams/%s.mmd" download>Mermaid file</a></p>\n\n'
                '??? note "Mermaid source (copy)"\n    ```text\n%s\n    ```\n' % (m.group(0), rel, name, rel, name, src))
    return re.sub(r"(?ms)^```mermaid\n(.*?)^```$", one, markdown), found


def on_page_markdown(markdown, page, **_):
    slug = re.sub(r"[^a-z0-9]+", "-", page.file.src_uri[:-3].lower()).strip("-")
    out, found = expand(markdown, slug, "../" * page.url.count("/"))
    DIAGRAMS.update(found)
    return out


def on_post_build(config, **_):
    d = os.path.join(config["site_dir"], "diagrams")
    os.makedirs(d, exist_ok=True)
    for name, src in DIAGRAMS.items():
        with open(os.path.join(d, name + ".mmd"), "w", encoding="utf-8", newline="\n") as f:
            f.write(src)
        with open(os.path.join(d, name + ".html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(PAGE % (name, name, html.escape(src)))
