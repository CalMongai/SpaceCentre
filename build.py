#!/usr/bin/env python3
"""Build the Cranfield Space Centre site.

Run it from this folder:

    python3 build.py

It takes the shared pieces in partials/ and the page content in pages/, and
writes the finished .html files into this folder. Those finished files are the
website — upload them exactly as before. partials/ and pages/ are the source;
they never need to go on the server.

WHAT TO EDIT
  partials/header.html .... the logo and the menu (shared by every page)
  partials/footer.html .... the footer (shared by every page)
  partials/head.html ...... fonts and stylesheet links (shared by every page)
  partials/scripts.html ... the mobile menu script (shared by every page)
  pages/<name>.html ....... the content of one page, and its title
  assets/styles.css ....... all styling, as before

ADDING A PAGE
  1. Create pages/newpage.html, starting with the same three-line block:
         ---
         title: New Page
         description: One sentence for Google and for link previews.
         ---
     then the page's content below it.
  2. Add one line to the menu in partials/header.html:
         <a href="newpage.html">New Page</a>
  3. Run python3 build.py

The "you are here" highlight in the menu is applied automatically: a menu link
pointing at the page being built gets class="active". Nothing to set by hand.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
PARTIALS = ROOT / "partials"
PAGES = ROOT / "pages"


def read(p):
    if not p.exists():
        sys.exit(f"ERROR: missing {p.relative_to(ROOT)}")
    return p.read_text()


def front_matter(text, where):
    """Pull the --- title/description --- block off the top of a page file."""
    if not text.startswith("---\n"):
        sys.exit(f"ERROR: {where} must start with a --- block giving title and description")
    _, block, body = text.split("---\n", 2)
    meta = {}
    for line in block.strip().split("\n"):
        if not line.strip():
            continue
        if ":" not in line:
            sys.exit(f"ERROR: {where}: '{line.strip()}' is not  key: value")
        k, v = line.split(":", 1)          # split once — descriptions contain colons
        meta[k.strip()] = v.strip()
    for required in ("title", "description"):
        if required not in meta:
            sys.exit(f"ERROR: {where} has no '{required}:' line")
    return meta, body


def menu_for(page):
    """The shared menu, with the current page's link marked active.

    Menu links are written plainly in partials/header.html. A link with no class
    of its own gets class="active" on its own page and class="" elsewhere; a link
    that already carries a class (the Contact button) is left alone.
    """
    out = []
    for line in HEADER.split("\n"):
        m = re.match(r'^(\s*)<a href="([^"]+)">(.*)$', line)
        if m:
            indent, href, rest = m.groups()
            cls = "active" if href == page else ""
            line = f'{indent}<a href="{href}" class="{cls}">{rest}'
        out.append(line)
    return "\n".join(out)


def fill(template, meta):
    return re.sub(r"\{\{(\w+)\}\}", lambda m: meta.get(m.group(1), m.group(0)), template)


HEAD = read(PARTIALS / "head.html").rstrip("\n")
HEADER = read(PARTIALS / "header.html").rstrip("\n")
FOOTER = read(PARTIALS / "footer.html").rstrip("\n")
SCRIPTS = read(PARTIALS / "scripts.html").rstrip("\n")

sources = sorted(PAGES.glob("*.html"))
if not sources:
    sys.exit(f"ERROR: no pages found in {PAGES}")

for src in sources:
    meta, body = front_matter(src.read_text(), f"pages/{src.name}")

    # anything below a "<!-- @scripts -->" line is JavaScript for this page alone,
    # and goes after the shared script rather than in the content
    if "<!-- @scripts -->" in body:
        content, page_scripts = body.split("<!-- @scripts -->", 1)
        page_scripts = "\n" + page_scripts.strip("\n")
    else:
        content, page_scripts = body, ""

    html = (fill(HEAD, meta) + "\n<body>\n" + menu_for(src.name) + "\n\n"
            + content.strip("\n") + "\n" + FOOTER + "\n" + SCRIPTS
            + page_scripts + "\n</body>\n</html>\n")

    (ROOT / src.name).write_text(html)
    print(f"  {src.name:20s} {len(html.splitlines()):4d} lines")

print(f"\nBuilt {len(sources)} pages. Open index.html to check, then upload the .html files and assets/.")
