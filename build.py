#!/usr/bin/env python3
"""Turn the markdown story files into the site's HTML pages.

Run it with no arguments. It reads every .md file in this folder that has
front matter (so README.md is ignored), and writes the file named by each
one's `output:` key.

    python3 build.py

You should only ever need to edit the .md files. This script and
template.tpl hold the layout, style.css holds the design.


WHAT THE MARKDOWN SUPPORTS
--------------------------

Front matter at the top, between two lines of three dashes. One key per
line. See story.md for the full set.

In the body:

    ## Heading            starts a new section, numbered automatically
    plain paragraphs      normal text, blank line between them
    > quoted line         becomes a large pull quote
    | Key | Value |       two or more of these become a spec table

Images use ordinary markdown, where the link text is the caption shown on
the page and the quoted title is the alt text read by screen readers.

    ![Caption here](images/thing.jpg "Description for screen readers.")

The layout of an image group is decided by how many images sit together
with no blank line between them.

    one image      a full width figure
    two images     a side by side pair
    three or more  a strip, five across on desktop

Inline you can use **bold**, *italic*, [links](https://example.com) and
`code`. Nothing else is needed, so nothing else is supported.
"""

import html
import json
import os
import re
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# Not template.html. Everything in this folder is published, so a file ending
# in .html is served as a page, and this one was live at /template.html with
# its {{placeholders}} showing. The extension is what makes that happen, so the
# extension is what changed. Anything reading this file by name wants .tpl now,
# including the paths list in .github/workflows/build.yml.
TEMPLATE = os.path.join(HERE, "template.tpl")

# The chart and the schematic are each drawn at two sizes so they stay readable
# on a phone, once per language. This used to be a hand written map of every
# pair, which is a line that gets forgotten the next time a language is added,
# and forgetting it does more than drop the phone image. A drawing that is not
# recognised here loses the card around it as well, so it would quietly render
# a shade different from the same drawing on every other page. The narrow twin
# is looked up on disk instead, so a language appears the moment it is drawn.

# A page can ask for its section numbers in Devanagari. Nothing else on the
# page is renumbered, because a milliamp reading is written the same way in
# both languages.
DEVANAGARI = str.maketrans("0123456789", "०१२३४५६७८९")

# A run of Latin technical text sitting inside a right to left sentence.
#
# This needs saying because it is not obvious and it is wrong by default. In
# an Arabic sentence, `2700 mA` comes out as `mA 2700`. The digits are read as
# an Arabic number because the words before them are Arabic, the unit is read
# as Latin, the space between them belongs to the Arabic, and the two end up
# as separate pieces which the line then lays out right to left. That is the
# Unicode algorithm working correctly on a string that did not say what it
# meant. The value and its unit are one thing and have to be marked as one.
#
# `bdi` is the element for exactly this. Only runs holding a Latin letter are
# wrapped. A bare number needs no help, and wrapping one would be noise.
#
# Set per page, because on a left to right page this must do nothing at all.
LTR_RUNS = False

# The letter class takes accented Latin too (Latin-1 letters, Latin Extended A
# and B, and Latin Extended Additional), so a source word like ghṛta is one run
# and not two halves around the ṛ. The run may carry an @ after its first
# character, so aighee@proton.me stays whole. Split, it drew as proton.me@aighee
# on the Arabic page.
_L = "A-Za-z0-9\u00c0-\u00d6\u00d8-\u00f6\u00f8-\u024f\u1e00-\u1eff"
# Q47, 23 Dec 2026 (Willa). A thousands comma between digits and a degree sign
# before a unit belong to the run too. Without them `4,600 mA` split into a bare
# `4,` and a wrapped `600 mA`, and `229.6 °F` wrapped only the F, so both could
# draw backwards on the Arabic page.
TECH_RUN = re.compile(
    rf"[{_L}](?:[{_L}.+\-/_@]|,(?=\d))*(?:[ \u00a0]\u00b0?[{_L}](?:[{_L}.+\-/_@]|,(?=\d))*)*")

# A tag and a character entity are both atomic. Splitting on them keeps the
# substitution out of href values, out of aria-label text and out of the
# middle of something like &middot;, all of which it would otherwise mangle.
ATOMIC = re.compile(r"(<[^>]*>|&[a-zA-Z]+;|&#\d+;)")


def _wrap_run(m):
    run = m.group(0)
    if not re.search("[A-Za-z]", run):
        return run
    # Q47. Sentence punctuation after the run stays outside it, so on an rtl
    # page `229.6 °F.` ends with its full stop at the left, not between the
    # unit and the Arabic word before it.
    core = run.rstrip(".+-/_@")
    return f'<bdi dir="ltr">{core}</bdi>{run[len(core):]}'


def protect_runs(text):
    """Wrap each Latin technical run, on a right to left page only."""
    if not LTR_RUNS:
        return text
    parts = ATOMIC.split(text)
    for i in range(0, len(parts), 2):          # the odd ones are the atoms
        parts[i] = TECH_RUN.sub(_wrap_run, parts[i])
    return "".join(parts)


# What a screen reader says for the [*] that points at the footnote. It is set
# per page from the front matter, because it was English on the Nepali page.
FOLLOW = {}
NOTE_LABEL = "See note about this chart"


# ---------------------------------------------------------------- image size

def image_size(path):
    """Return (width, height) for a jpg, png or svg, or None if unknown.

    Reading the headers directly keeps this script free of dependencies, so
    the GitHub Action does not have to install anything.
    """
    full = os.path.join(HERE, path)
    if not os.path.exists(full):
        print(f"  warning, missing image {path}", file=sys.stderr)
        return None
    if path.lower().endswith(".svg"):
        head = open(full, "r", encoding="utf-8", errors="replace").read(2000)
        m = re.search(r'viewBox="[\d.]+ [\d.]+ ([\d.]+) ([\d.]+)"', head)
        return (int(float(m.group(1))), int(float(m.group(2)))) if m else None
    with open(full, "rb") as fh:
        data = fh.read(32)
        if data[:8] == b"\x89PNG\r\n\x1a\n":
            fh.seek(16)
            return struct.unpack(">II", fh.read(8))
        if data[:2] != b"\xff\xd8":
            return None
        fh.seek(2)
        while True:
            b = fh.read(1)
            while b and b != b"\xff":
                b = fh.read(1)
            marker = fh.read(1)
            while marker == b"\xff":
                marker = fh.read(1)
            if not marker:
                return None
            # Start of frame markers carry the dimensions
            if marker[0] in set(range(0xC0, 0xD0)) - {0xC4, 0xC8, 0xCC}:
                fh.read(3)
                h, w = struct.unpack(">HH", fh.read(4))
                return (w, h)
            size = struct.unpack(">H", fh.read(2))[0]
            fh.seek(size - 2, os.SEEK_CUR)


# ------------------------------------------------------------------- inlines

def inline(text):
    """Apply the small set of inline markdown we use."""
    out = html.escape(text, quote=False)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", out)
    out = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', out)
    # [*] in a caption points at the note in the footer
    out = out.replace(
        "[*]",
        f'<a href="#note" aria-label="{html.escape(NOTE_LABEL, quote=True)}">*</a>')
    return protect_runs(out)


IMAGE_RE = re.compile(r'^!\[(?P<caption>.*?)\]\((?P<src>\S+?)(?:\s+"(?P<alt>[^"]*)")?\)\s*$')
ROW_RE = re.compile(r"^\|(?P<cells>.+)\|\s*$")


# -------------------------------------------------------------------- blocks

def responsive_variant(src):
    """The phone sized twin of a drawing, if one has been generated."""
    if not src.endswith(".svg"):
        return None
    stem, _, ext = src.rpartition(".")
    if stem.endswith("-narrow"):
        return None
    narrow = f"{stem}-narrow.{ext}"
    return narrow if os.path.exists(os.path.join(HERE, narrow)) else None


def figure(src, caption, alt, in_group):
    size = image_size(src)
    dims = f' width="{size[0]}" height="{size[1]}"' if size else ""
    alt_attr = html.escape(alt or caption, quote=True)
    cap = f"\n      <figcaption>{inline(caption)}</figcaption>" if caption else ""

    lazy = ' loading="lazy" decoding="async"'

    narrow = responsive_variant(src)
    if narrow:
        # The chart carries no shadow of its own, the card around it does.
        #
        # These two get the same lazy attributes as every other figure. They
        # used not to, because `lazy` was worked out after this branch had
        # already returned, and the wiring diagram is a 101 kB drawing sitting
        # well below the fold on the machine page.
        img = (f'<img src="{src}"{dims} alt="{alt_attr}"{lazy}>')
        # The source needs its own dimensions. Without them the browser
        # reserves the box from the img attributes, which describe the wide
        # drawing, so on a phone the wiring diagram is reserved at 1120 by 740
        # and arrives at 460 by 900. Now that both drawings are lazy, that jump
        # happens under the reader's thumb rather than before they get there.
        nsize = image_size(narrow)
        ndims = f' width="{nsize[0]}" height="{nsize[1]}"' if nsize else ""
        return (
            "    <figure>\n"
            '      <div class="chart">\n'
            "        <picture>\n"
            f'          <source media="(max-width: 620px)" srcset="{narrow}"{ndims}>\n'
            f"          {img}\n"
            "        </picture>\n"
            "      </div>"
            f"{cap}\n    </figure>"
        )

    indent = "      " if in_group else "    "
    return (
        f"{indent}<figure>\n"
        f'{indent}  <img src="{src}"{dims} alt="{alt_attr}"{lazy}>\n'
        + (f"{indent}  <figcaption>{inline(caption)}</figcaption>\n" if caption else "")
        + f"{indent}</figure>"
    )


def image_group(images):
    """One image is a plain figure. Two make a pair. More make a strip."""
    if len(images) == 1:
        return figure(*images[0], in_group=False)
    cls = "pair" if len(images) == 2 else "ladder"
    inner = "\n".join(figure(*im, in_group=True) for im in images)
    return f'    <div class="{cls}">\n{inner}\n    </div>'


def spec_table(rows):
    items = "\n".join(
        f'      <li><span class="k">{inline(k)}</span>'
        f'<span class="v">{inline(v)}</span></li>'
        for k, v in rows
    )
    return f'    <ul class="spec" role="list">\n{items}\n    </ul>'


# -------------------------------------------------------------------- parsing

def split_front_matter(text):
    if not text.startswith("---"):
        return None, text
    _, fm, body = text.split("---", 2)
    meta = {}
    for line in fm.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    return meta, body.strip()


def parse_section(body):
    """Turn one section's markdown into a list of rendered HTML blocks."""
    blocks, images, rows, para = [], [], [], []

    def flush_para():
        if para:
            blocks.append(f"    <p>{inline(' '.join(para))}</p>")
            para.clear()

    def flush_images():
        if images:
            blocks.append(image_group(list(images)))
            images.clear()

    def flush_rows():
        if rows:
            blocks.append(spec_table(list(rows)))
            rows.clear()

    def flush_all():
        flush_para()
        flush_images()
        flush_rows()

    for raw in body.split("\n"):
        line = raw.rstrip()
        if not line.strip():
            flush_all()
            continue

        m = IMAGE_RE.match(line.strip())
        if m:
            flush_para()
            flush_rows()
            images.append((m.group("src"), m.group("caption"), m.group("alt")))
            continue

        m = ROW_RE.match(line.strip())
        if m:
            cells = [c.strip() for c in m.group("cells").split("|")]
            if len(cells) == 2 and not all(set(c) <= set("-: ") for c in cells):
                flush_para()
                flush_images()
                rows.append((cells[0], cells[1]))
                continue

        if line.strip().startswith(">"):
            flush_all()
            blocks.append(f'    <p class="pull">{inline(line.strip()[1:].strip())}</p>')
            continue

        flush_images()
        flush_rows()
        para.append(line.strip())

    flush_all()
    return blocks


def render_sections(body, numerals="latin"):
    parts = re.split(r"^## +", body, flags=re.M)
    out = []
    for n, chunk in enumerate([p for p in parts if p.strip()], 1):
        heading, _, rest = chunk.partition("\n")
        num = f"{n:02d}"
        if numerals == "devanagari":
            num = num.translate(DEVANAGARI)
        blocks = "\n".join(parse_section(rest))
        if n == 1:
            # the very first paragraph on a page carries the standfirst weight
            blocks = blocks.replace("    <p>", '    <p class="lead">', 1)
        out.append(
            '<section class="wrap">\n'
            f'  <p class="num">{num}</p>\n'
            f"  <h2>{inline(heading.strip())}</h2>\n"
            f"{blocks}\n"
            "</section>"
        )
    return "\n\n".join(out)


# --------------------------------------------------------------------- render

# ------------------------------------------------------------------ languages

# Q47, 23 Dec 2026 (Willa). Every output this run will write, filled by a
# pre-scan in main() before any page is rendered, so a page can tell which of
# its siblings exist. Empty when build() is called on its own.
PAGES = set()
LANG = "en"

# The site's own pages that exist once per language. A translated page that
# links to the English name of one of them is sent to its own language's copy
# instead, when that copy is being built. So a translator can copy
# `href=beasts.html` from the master untouched and the French page still lands
# on beasts-fr.html.
LOCAL_STEMS = ("index", "beasts", "beast")
LOCAL_HREF = re.compile(r'href="(\./|(?:index|beasts|beast)\.html)(#[^"]*)?"')

# The four drawn charts. A translated page names the English file and gets
# the `-XX` twin written by make_chartlangs.py when it exists, so the image
# paths stay identical to the master for check_lang.
LOCAL_CHARTS = ("images/churn.svg", "images/foam.svg",
                "images/howmade/churn-watts.svg", "images/howmade/brown-temp.svg")


def local_href(href):
    """An English page name, swapped for this language's copy if it is built."""
    if LANG == "en":
        return href
    m = re.match(r"^(\./|(?:index|beasts|beast)\.html)(#.*)?$", href)
    if not m:
        return href
    stem = "index" if m.group(1) == "./" else m.group(1)[:-5]
    name = page_file(stem, "-" + LANG)
    if PAGES and name not in PAGES:
        return href
    return name + (m.group(2) or "")


def localise_links(markup):
    if LANG == "en":
        return markup
    return LOCAL_HREF.sub(lambda m: f'href="{local_href(m.group(1) + (m.group(2) or ""))}"', markup)


def local_chart(src):
    """The `-XX` twin of a chart, when this page is translated and it exists."""
    if LANG == "en" or src not in LOCAL_CHARTS:
        return src
    stem, _, ext = src.rpartition(".")
    twin = f"{stem}-{LANG}.{ext}"
    return twin if os.path.exists(os.path.join(HERE, twin)) else src


def languages(meta):
    """The site's languages, in the order they are declared in site.md.

    One entry per language, `code|label|locale`, separated by semicolons. The
    label is written in the language itself, because that is what a reader
    scanning the masthead for their own language is looking for.

        languages: en|English|en_GB ; ne|\u0928\u0947\u092a\u093e\u0932\u0940|ne_NP

    The file suffix is derived from the code, so `story.md` with `stem: index`
    becomes index.html in English and index-ne.html in Nepali. English carries
    no suffix because it was the first version of the site and its filenames
    are the ones already linked to from elsewhere.
    """
    out = []
    for part in meta.get("languages", "").split(";"):
        bits = [b.strip() for b in part.split("|")]
        if len(bits) == 3 and bits[0]:
            code, label, locale = bits
            out.append({"code": code, "label": label, "locale": locale,
                        "suffix": "" if code == "en" else "-" + code})
    return out


# The languages that read right to left. Nothing else in the build cares which
# way a language runs, because the stylesheet is written in logical properties
# rather than lefts and rights, so a `dir` on the html element is the whole of
# it. Keeping the set here rather than in the `languages:` line means a page
# cannot be given the wrong one by a typo in site.md, and a page that genuinely
# needs to disagree can still set `dir` in its own front matter.
RTL = {"ar", "he", "fa", "ur", "yi", "ps", "sd", "ckb", "dv"}


def direction(code):
    """`rtl` or `ltr` for a language code, ignoring any region after it."""
    return "rtl" if code.split("-")[0].lower() in RTL else "ltr"


def page_file(stem, suffix):
    return f"{stem}{suffix}.html"


def page_url(base, stem, suffix):
    """The absolute URL of one page.

    The English story page is served as the bare directory rather than
    index.html, because that is the address the site is linked by, so the
    canonical URL has to collapse to it or two URLs serve one page.
    """
    name = page_file(stem, suffix)
    if name == "index.html":
        return base
    return base + name


def alternates(meta):
    """Every language version of this page except the one being written."""
    stem, base = meta.get("stem"), meta.get("site_url", "")
    if not stem:
        return []
    here = meta.get("lang", "en")
    # The href has to be the same address the canonical names, or the
    # switcher hands every reader of the other nineteen languages the second
    # URL for the English home page, which is the thing page_url() exists to
    # avoid.
    def href(lang):
        url = page_url(base, stem, lang["suffix"])
        return "./" if url.rstrip("/") == base.rstrip("/") else page_file(stem, lang["suffix"])

    # Q47, 23 Dec 2026 (Willa). Only languages whose page this build actually
    # writes. While the story is English only, beasts.html offers nothing, and
    # as each beasts-XX lands it appears in every sibling's switcher and
    # hreflang set with no front matter edit. Byte identical before Q47,
    # because every index and beast page already existed.
    return [{**lang, "href": href(lang),
             "url": page_url(base, stem, lang["suffix"])}
            for lang in languages(meta) if lang["code"] != here
            and (not PAGES or page_file(stem, lang["suffix"]) in PAGES)]


def home_href(meta):
    """The story page in the language being read.

    The mark is what a reader clicks to get back, and it has to land them in
    the language they were already in rather than dropping them into English.
    It is a link on the story page too. A self link does nothing, but people
    click a wordmark without thinking and one that quietly ignores them reads
    as broken, which is exactly what happened the first time this shipped.
    """
    here = meta.get("lang", "en")
    suffix = "" if here == "en" else "-" + here
    target = page_file("index", suffix)
    return "./" if target == "index.html" else target


def here_label(meta):
    """What this page's own language calls itself, for the switcher button."""
    here = meta.get("lang", "en")
    for lang in languages(meta):
        if lang["code"] == here:
            return lang["label"]
    return here.upper()


def render_switcher(meta):
    """The language disclosure, shared by the classic and the v3 masthead."""
    # The languages go behind a disclosure rather than sitting in the line.
    # Nine of them already wrapped to a second row inside the text column, and
    # the plan is more. `details` does this with no JavaScript at all, which
    # keeps the site at zero, and it is keyboard operable as it comes.
    #
    # One switcher link per other language, labelled in the language it leads
    # to and carrying that language so a screen reader says the word properly.
    others = alternates(meta)
    if not others:
        return ""
    # Each link carries its own direction as well as its own language. The
    # names are bare words so most of them would come out right anyway, but
    # a right to left name sitting in a left to right list is exactly the
    # case the bidi algorithm needs telling about, and the panel is the one
    # place on the site where all of the languages are on screen at once.
    # The direction belongs on an inline, not on the block. On the
    # block it also resolves `text-align: start` to the other side, so the
    # Arabic name sat flush right while the eighteen around it sat flush
    # left. `bdi` isolates the name exactly as before and leaves the row
    # alone.
    items = "".join(
        f'<li><a class="lang" href="{a["href"]}" lang="{a["code"]}" '
        f'hreflang="{a["code"]}">'
        f'<bdi dir="{direction(a["code"])}">{a["label"]}</bdi>'
        f'</a></li>' for a in others)
    label = here_label(meta)
    # The word in front of the language name was hard coded English on
    # every page, so a screen reader on the Arabic or the Japanese page
    # read out one English word from nowhere. It comes from the front
    # matter now, the same way the chart note label does, and falls back
    # to English only where English is the page.
    word = meta.get("lang_label", "Language")
    return (
        f'<details class="langs"><summary aria-label="{word}, '
        f'{label}"><span class="here">{label}</span></summary>'
        f'<ul lang="" role="list">{items}</ul></details>')


def render_nav(meta):
    # the mark is decorative here, the name is right beside it, so alt is empty
    glyph = (f'<img src="logo.svg" alt="" width="24" height="24">'
             f'{meta.get("mark", "")}')
    mark = f'  <a class="mark" href="{home_href(meta)}">{glyph}</a>'

    links = []
    if meta.get("nav_text"):
        arrow = "&lsaquo; " if meta.get("nav_side") == "left" else ""
        tail = "" if arrow else " &rsaquo;"
        links.append(f'<a class="page" href="{meta["nav_href"]}">'
                     f'{arrow}{meta["nav_text"]}{tail}</a>')

    # The review link, and it sits in the masthead rather than only in the
    # footer because of where people actually arrive. The QR code on the jars
    # is a TinyURL made without an account, so it cannot be repointed, and it
    # lands every single jar holder on the English home page. From there the
    # only mention of reviewing was a sentence of body prose below a video
    # embed, 1.4 screens down, which nobody holding a jar was ever going to
    # find. Measured: the footer alone put it 18.8 screens down.
    #
    # Q47 step 8, 23 Dec 2026. The label was English on every language from
    # 20 Oct, because the form behind it is English only. The ED's order now
    # is that it reads in the page's language. A page that sets its own
    # `review_text` gets it in its own voice. The site.md default is English
    # and keeps `lang="en"` so a screen reader does not read it wrongly.
    if meta.get("review_text"):
        links.append(
            f'<a class="page want" href="{html.escape(meta.get("review_href", ""), quote=True)}"'
            f'{en_attr("review_text")}>{html.escape(meta["review_text"])}</a>')

    switcher = render_switcher(meta)
    if switcher:
        links.append(switcher)

    if not links:
        return mark

    group = '  <nav class="links">' + "".join(links) + "</nav>"
    return f"{group}\n{mark}" if meta.get("nav_side") == "left" else f"{mark}\n{group}"


def render_head_links(meta):
    """Canonical, og:locale and an hreflang line per language.

    Every version points at itself and at all the others, which is what tells
    a search engine they are one page in several languages rather than several
    pages. x-default goes to English, as the version to fall back to.
    """
    out = []
    if meta.get("locale"):
        out.append(f'<meta property="og:locale" content="{meta["locale"]}">')
    alts = alternates(meta)
    for alt in alts:
        out.append('<meta property="og:locale:alternate" '
                   f'content="{alt["locale"]}">')
    here = meta.get("og_url")
    if here:
        out.append(f'<link rel="canonical" href="{here}">')
    if here and alts:
        out.append(f'<link rel="alternate" hreflang="{meta.get("lang", "en")}" '
                   f'href="{here}">')
        for alt in alts:
            out.append(f'<link rel="alternate" hreflang="{alt["code"]}" '
                       f'href="{alt["url"]}">')
        english = here if meta.get("lang", "en") == "en" else next(
            (a["url"] for a in alts if a["code"] == "en"), here)
        out.append(f'<link rel="alternate" hreflang="x-default" href="{english}">')
    return "\n".join(out)


def render_video(meta):
    vid = meta.get("video")
    if not vid:
        return ""
    caption = meta.get("video_caption", "")
    cap = f"\n    <figcaption>{inline(caption)}</figcaption>" if caption else ""
    return (
        '\n<div class="wrap">\n'
        '  <figure class="video-figure">\n'
        '    <div class="video">\n'
        f'      <iframe src="https://www.youtube-nocookie.com/embed/{vid}" '
        f'loading="lazy" '
        f'title="{html.escape(meta.get("og_title", "Video"), quote=True)}" '
        'allow="accelerometer; autoplay; clipboard-write; encrypted-media; '
        'gyroscope; picture-in-picture; web-share" '
        'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>\n'
        "    </div>"
        f"{cap}\n  </figure>\n</div>\n"
    )


def render_footer(meta):
    lines = []
    if meta.get("footnote"):
        # the marker is added here, so strip one if it was typed in the markdown
        note = meta["footnote"].lstrip("*").strip()
        lines.append(f'  <p id="note">* {inline(note)}</p>')
    if meta.get("credit"):
        lines.append(f'  <p>{inline(meta["credit"])}</p>')
    if meta.get("contact_email"):
        label = meta.get("contact_text", "Questions, corrections, or you have made this yourself")
        addr = meta["contact_email"]
        lines.append(f'  <p class="contact">{inline(label)} '
                     f'<a href="mailto:{addr}">{addr}</a></p>')
    if meta.get("footer_links"):
        # the privacy and terms links, set once in site.md so every page carries
        # them. Google's OAuth review wants both reachable from the home page.
        # These two labels stay English on every page, because the pages
        # they lead to are English only. Saying so is what stops a Japanese or
        # an Arabic screen reader pronouncing them in its own voice.
        # Q47 step 8. A page that sets its own `footer_links` has the labels
        # in its own language. The pages and the form behind them are still
        # English, so hreflang stays and only `lang` goes.
        legal = inline(meta["footer_links"]).replace(
            "<a href=", f'<a{en_attr("footer_links")} hreflang="en" href=')
        lines.append(f'  <p class="legal">{legal}</p>')
    return "\n".join(lines)


def render_next(meta):
    if not meta.get("next_text"):
        return ""
    arrow = "&lsaquo; " if meta.get("nav_side") == "left" else " &rsaquo;"
    # Escaped, because this block can now point off the site at a URL with a
    # query string in it, and a bare & in an attribute is a parse error under
    # the strict HTML5 reading that integrity.py does. Every value these two
    # keys held before was a plain word and a bare filename, so the pages that
    # already existed come out byte identical. The arrow is added after the
    # escaping, since it is an entity written here rather than typed into the
    # markdown, which is the distinction the title separator got wrong.
    text = html.escape(meta["next_text"], quote=False)
    label = (f"{arrow}{text}" if meta.get("nav_side") == "left"
             else f"{text}{arrow}")
    href = html.escape(meta.get("next_href", ""), quote=True)
    blurb = meta.get("next_blurb", "")
    return (
        '\n  <div class="next">\n'
        f'    <a href="{href}">{label}</a>\n'
        + (f"    <p>{inline(blurb)}</p>\n" if blurb else "")
        + "  </div>"
    )


def absolute(meta, img=None):
    """A full URL for an image, which link previews and schema both need.

    Defaults to og:image. The structured data passes its own, because the
    social card carries the title in big type and a search result wants a
    photograph of the thing instead.
    """
    img = img or meta.get("og_image", "")
    base = meta.get("og_url", "")
    if not img or img.startswith("http"):
        return img
    root = base.rsplit("/", 1)[0] + "/" if base.endswith(".html") else base
    return root.rstrip("/") + "/" + img.lstrip("/")


def load_site():
    """Settings shared by every page, from site.md.

    That file has no `output` key so it is never built as a page of its own.
    A page's own front matter wins over anything set there, which is what
    lets one line in site.md change the contact address everywhere.
    """
    path = os.path.join(HERE, "site.md")
    if not os.path.exists(path):
        return {}
    meta, _ = split_front_matter(open(path, encoding="utf-8").read())
    meta = dict(meta or {})
    meta.pop("output", None)
    return meta


def render_schema(meta):
    """One block of JSON-LD per page, describing it as an article.

    Only what is already on the page goes in. There is no publication date in
    the front matter and one is not invented here, because a wrong date is
    worse to a search engine than no date. `inLanguage` plus the alternates
    already in the head are what tell it these are one article in nine
    languages rather than nine articles.
    """
    base = meta.get("site_url", "")
    if not base or not meta.get("headline"):
        return ""
    data = {
        "@context": "https://schema.org",
        "@type": meta.get("schema_type", "Article"),
        "headline": meta.get("og_title") or meta.get("headline", ""),
        "description": meta.get("og_description") or meta.get("description", ""),
        "image": absolute(meta, meta.get("schema_image")),
        "inLanguage": meta.get("lang", "en"),
        "mainEntityOfPage": {"@type": "WebPage", "@id": meta.get("og_url", base)},
        "isAccessibleForFree": True,
    }
    if meta.get("author"):
        data["author"] = {"@type": "Person", "name": meta["author"]}
    if meta.get("og_site_name"):
        data["isPartOf"] = {"@type": "WebSite", "name": meta["og_site_name"],
                            "url": base}
    body = json.dumps(data, ensure_ascii=False, indent=2)
    return f'<script type="application/ld+json">\n{body}\n</script>'


# ------------------------------------------------------------------ v3 layout

# REDESIGN 2026. A page whose front matter says `layout: v3` is the memorial
# design approved by the ED on 22 Dec 2026. Every section of it is laid out for
# its own material, so the numbered `##` grammar above cannot describe it. It
# uses a small block grammar instead, still plain markdown, so translators only
# ever touch prose.
#
#   ::: section.tradition#id aria-labelledby=h-old    opens an element
#   :::                                               closes the last one
#   # Title / ## Heading {#id} / ### Sub heading {#id}  (### is h2.sub-h)
#   {.dateline} A paragraph with a class
#   ![caption](images/x.jpg "alt"){.full crop-pan}    a figure. `eager` drops
#                                                     lazy loading, `bare` is
#                                                     an img with no figure
#   ![cap](x.jpg "alt"){.slot}   renders only once x.jpg exists
#   !loop[cap](images/x "alt" y.jpg)   silent loop from x.mp4, x.webm,
#                     x-poster.jpg, with y.jpg as the still for reduced
#                     motion and until the clip exists
#   [^2]                                              superscript to source 2
#   inside ::: ol   - [1] text  (a source)   - {10:31} text  (a timed line)
#   inside ::: dl   Key | Value
#   inside ::: table   | a | b |, first row is the head, {.drawn} cell class,
#                      trailing {note} becomes a <span>
#   a caption or list item that starts with {10:58} gets a <time>
#
# Pages without the key build exactly as before. Old translations keep the
# classic stylesheet until each one is replaced by a v3 translation.

TEMPLATE_V3 = os.path.join(HERE, "template-v3.tpl")
V3_IMAGE = re.compile(r'^!\[(?P<cap>.*)\]\((?P<src>\S+?)(?:\s+"(?P<alt>[^"]*)")?\)'
                      r'(?:\{(?P<cls>[^}]*)\})?\s*$')


def v3_inline(text, timed=False):
    out = inline(text)
    out = re.sub(r"\[\^(\d+)\]", r'<sup class="s"><a href="#src\1">\1</a></sup>', out)
    if timed:
        out = re.sub(r"^\{([^}.][^}]*)\}\s*", r"<time>\1</time> ", out)
    return out


def v3_open(spec):
    # Split by hand rather than with shlex, so an apostrophe inside a
    # translated aria-label (French l'heure) is only a letter. A value with
    # spaces is written "aria-label=..." or aria-label="...".
    toks = [a or b or c for a, b, c in
            re.findall(r'"([^"]*)"|(\S+="[^"]*")|(\S+)', spec)]
    toks = [t.replace('="', "=", 1)[:-1] if re.match(r'^\S+="', t) else t for t in toks]
    m = re.match(r"^([a-z][a-z0-9]*)?((?:[.#][\w-]+)*)$", toks[0])
    tag = m.group(1) or "div"
    ids = re.findall(r"#([\w-]+)", m.group(2))
    classes = re.findall(r"\.([\w-]+)", m.group(2))
    attrs = ""
    if classes:
        attrs += f' class="{" ".join(classes)}"'
    if ids:
        attrs += f' id="{ids[0]}"'
    for t in toks[1:]:
        k, _, v = t.partition("=")
        attrs += f' {k}="{html.escape(v, quote=True)}"'
    return tag, attrs


V3_LOOP = re.compile(r'^!loop\[(?P<cap>.*)\]\((?P<stem>\S+?)(?:\s+"(?P<alt>[^"]*)")?'
                     r'(?:\s+(?P<still>\S+))?\)\s*$')


def v3_loop(m):
    """A silent looping clip, 23 Dec 2026 (Q45).

    `!loop[Churn](images/howmade/churn-loop "alt")` names a stem. It renders
    only when `stem.mp4` and `stem-poster.jpg` exist beside build.py, so a
    slot can wait in the markdown for Media's files and cost nothing until
    they land. WebM first, MP4 second, both gated on the reader not having
    asked for less motion, so those readers get no download and the stills
    the stylesheet shows them instead.
    """
    stem, cap = m.group("stem"), m.group("cap")
    alt = m.group("alt") or cap
    mp4, poster, webm = f"{stem}.mp4", f"{stem}-poster.jpg", f"{stem}.webm"
    still = m.group("still")
    sdims = ""
    if still:
        ssize = image_size(still)
        sdims = f' width="{ssize[0]}" height="{ssize[1]}"' if ssize else ""
    if not (os.path.exists(os.path.join(HERE, mp4)) and os.path.exists(os.path.join(HERE, poster))):
        # No clip yet. The still stands in as an ordinary frame, so the film
        # keeps its count and order either way.
        if not still:
            return ""
        fc = f"\n    <figcaption>{v3_inline(cap)}</figcaption>" if cap else ""
        return (f'<figure>\n    <img src="{still}" alt="{html.escape(alt, quote=True)}"{sdims}'
                f' loading="lazy">{fc}\n  </figure>')
    size = image_size(poster)
    dims = f' width="{size[0]}" height="{size[1]}"' if size else ""
    motion = ' media="(prefers-reduced-motion: no-preference)"'
    srcs = []
    if os.path.exists(os.path.join(HERE, webm)):
        srcs.append(f'      <source src="{webm}" type="video/webm"{motion}>')
    srcs.append(f'      <source src="{mp4}" type="video/mp4"{motion}>')
    fc = f"\n    <figcaption>{v3_inline(cap)}</figcaption>" if cap else ""
    return (f'<figure class="loop">\n'
            f'    <video muted autoplay loop playsinline preload="metadata" poster="{poster}"{dims}'
            f' aria-label="{html.escape(alt, quote=True)}">\n' + "\n".join(srcs) +
            f"\n    </video>" +
            (f'\n    <img class="still" src="{still}" alt="{html.escape(alt, quote=True)}"{sdims} loading="lazy">'
             if still else "") + f"{fc}\n  </figure>")


def v3_figure(m):
    src, cap, alt = local_chart(m.group("src")), m.group("cap"), m.group("alt") or m.group("cap")
    cls = (m.group("cls") or "").replace(".", " ").split()
    # `slot` marks a photograph that is promised but not yet here (the ED's
    # Nepal village pictures, 23 Dec). It renders once the file exists.
    if "slot" in cls:
        if not os.path.exists(os.path.join(HERE, src)):
            return ""
        cls = [c for c in cls if c != "slot"]
    eager = "eager" in cls or "bare" in cls
    bare = "bare" in cls
    cls = [c for c in cls if c not in ("eager", "bare")]
    size = image_size(src)
    dims = f' width="{size[0]}" height="{size[1]}"' if size else ""
    lazy = "" if eager else ' loading="lazy"'
    img = f'<img src="{src}" alt="{html.escape(alt, quote=True)}"{dims}{lazy}>'
    if bare:
        return img
    narrow = responsive_variant(src)
    if narrow:
        nsize = image_size(narrow)
        ndims = f' width="{nsize[0]}" height="{nsize[1]}"' if nsize else ""
        img = ("<picture>\n"
               f'      <source media="(max-width: 700px)" srcset="{narrow}"{ndims}>\n'
               f"      {img}\n    </picture>")
    c = f' class="{" ".join(cls)}"' if cls else ""
    fc = f"\n    <figcaption>{v3_inline(cap, timed=True)}</figcaption>" if cap else ""
    return f"<figure{c}>\n    {img}{fc}\n  </figure>"


def v3_cell(text, tag, scope=None):
    cls = ""
    m = re.match(r"^\{\.([\w-]+)\}\s*", text)
    if m:
        cls, text = f' class="{m.group(1)}"', text[m.end():]
    span = ""
    m = re.search(r"\s*\{([^}.][^}]*)\}$", text)
    if m:
        span, text = f"<span>{inline(m.group(1))}</span>", text[:m.start()]
    sc = f' scope="{scope}"' if scope else ""
    return f"<{tag}{sc}{cls}>{v3_inline(text)}{span}</{tag}>"


def render_v3(body):
    out, para, stack = [], [], []
    rows = {"n": 0}

    def flush():
        if para:
            text = " ".join(para)
            para.clear()
            m = re.match(r"^\{\.([\w-]+)\}\s*", text)
            cls = ""
            if m:
                cls, text = f' class="{m.group(1)}"', text[m.end():]
            out.append(f"<p{cls}>{v3_inline(text)}</p>")

    for raw in body.split("\n"):
        line = raw.strip()
        top = stack[-1] if stack else None
        if not line:
            flush()
            continue
        if line == ":::":
            flush()
            tag = stack.pop()
            if tag == "table":
                out.append("</tbody>")
            out.append(f"</{tag}>\n" if tag == "section" else f"</{tag}>")
            continue
        if line.startswith(":::"):
            flush()
            tag, attrs = v3_open(line[3:].strip())
            stack.append(tag)
            rows["n"] = 0
            out.append(f"<{tag}{attrs}>")
            continue
        m = re.match(r"^(#{1,3})\s+(.*?)(?:\s+\{#([\w-]+)\})?$", line)
        if m:
            flush()
            level, text, hid = len(m.group(1)), m.group(2), m.group(3)
            tag = "h1" if level == 1 else "h2"
            attrs = (f' id="{hid}"' if hid else "") + (' class="sub-h"' if level == 3 else "")
            out.append(f"<{tag}{attrs}>{v3_inline(text)}</{tag}>")
            continue
        # FOLLOW DOOR, 23 Dec 2026 (Q48). A line reading `!follow` becomes a
        # "Follow Beast 3" link only when site.md sets `follow_href`. Until the
        # ED picks the channel and switches it on, the key is blank and the
        # line renders nothing at all, so the page is byte identical either way.
        if line.strip() == "!follow":
            flush()
            href, text = FOLLOW.get("href", ""), FOLLOW.get("text", "")
            if href and text:
                out.append(f'<p class="follow"><a href="{html.escape(href, quote=True)}">'
                           f'{html.escape(text)}</a></p>')
            continue
        m = V3_LOOP.match(line)
        if m:
            flush()
            fig = v3_loop(m)
            if fig:
                out.append(fig)
            continue
        m = V3_IMAGE.match(line)
        if m:
            flush()
            fig = v3_figure(m)
            if fig:
                out.append(fig)
            continue
        if top == "ol" and line.startswith("- "):
            item = line[2:].strip()
            s = re.match(r"^\[(\d+)\]\s*", item)
            if s:
                n = s.group(1)
                out.append(f'<li id="src{n}"><span class="k">{n}</span>'
                           f"{v3_inline(item[s.end():])}</li>")
            else:
                out.append(f"<li>{v3_inline(item, timed=True)}</li>")
            continue
        if top == "dl" and "|" in line:
            k, _, v = line.partition("|")
            out.append(f"<dt>{v3_inline(k.strip())}</dt><dd>{v3_inline(v.strip())}</dd>")
            continue
        if top == "table" and line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if rows["n"] == 0:
                out.append("<thead>\n<tr>" + "".join(v3_cell(c, "th", "col") for c in cells)
                           + "</tr>\n</thead>\n<tbody>")
            else:
                out.append("<tr>" + v3_cell(cells[0], "th", "row")
                           + "".join(v3_cell(c, "td") for c in cells[1:]) + "</tr>")
            rows["n"] += 1
            continue
        para.append(line)
    flush()
    if stack:
        raise SystemExit(f"v3 page left open: {stack}")
    return "\n".join(out)


def render_nav_v3(meta):
    mark = html.escape(meta.get("mark", "AI Ghee"))
    links = []
    if meta.get("nav_text"):
        links.append(f'<a href="{html.escape(local_href(meta.get("nav_href", "")), quote=True)}">'
                     f'{html.escape(meta["nav_text"])}</a>')
    # REDESIGN 2026, 22 Dec. v3 shipped with no switcher, so a jar holder on
    # the English page had no way to find the twenty translations. It is the
    # same zero JavaScript disclosure the classic masthead used, generated from
    # the `languages:` line, sitting after the page link. The mark goes home
    # in the language being read, not to the English page.
    # The first page the QR lands on carries the review link up here, where a
    # jar holder looks, as the classic masthead did from 20 Oct 2026. Opt in by
    # `nav_review`, the form address, so other v3 pages stay byte identical.
    # Q48, the follow door, switched off until `follow_href` is set (ED only).
    if meta.get("follow_href") and meta.get("follow_text"):
        links.append(f'<a class="follow" href="{html.escape(meta["follow_href"], quote=True)}">'
                     f'{html.escape(meta["follow_text"])}</a>')
    if meta.get("nav_review") and meta.get("review_text"):
        links.append(f'<a class="want" href="{html.escape(meta["nav_review"], quote=True)}"'
                     f'{en_attr("review_text")}>{html.escape(meta["review_text"])}</a>')
    switcher = render_switcher(meta)
    if switcher:
        links.append(switcher)
    nav = f'\n  <nav class="links">{"".join(links)}</nav>' if links else ""
    return (f'  <a class="mark" href="{home_href(meta)}"><img src="logo.svg" alt="" width="24" height="24">'
            f"{mark}</a>{nav}")


def en_attr(key):
    """` lang="en"` for a string that came from site.md, nothing for one the
    page set itself (Q47 step 8, site wide strings per language)."""
    return "" if key in OWN_KEYS else ' lang="en"'


OWN_KEYS = set()


def build(md_path, template, site=None):
    meta, body = split_front_matter(open(md_path, encoding="utf-8").read())
    if meta is None or "output" not in meta:
        return None
    OWN_KEYS.clear()
    OWN_KEYS.update(k for k in meta if meta.get("lang", "en") != "en")
    meta = {**(site or {}), **meta}
    meta.setdefault("lang", "en")
    meta.setdefault("dir", direction(meta["lang"]))
    globals()["NOTE_LABEL"] = meta.get("note_label", "See note about this chart")
    globals()["LTR_RUNS"] = meta["dir"] == "rtl"
    globals()["LANG"] = meta["lang"]
    globals()["FOLLOW"] = {"href": meta.get("follow_href", "").strip(),
                           "text": meta.get("follow_text", "").strip()}

    # HOW IT'S MADE, 22 Dec 2026 (Q45, preview only). `layout: home` is the
    # short first page the QR lands on. It is written in the v3 block grammar
    # and adds one stylesheet of its own, named by `extra_stylesheet`, so its
    # rules cannot leak into the story or the parts page.
    v3 = meta.get("layout") in ("v3", "home")
    if v3:
        template = open(TEMPLATE_V3, encoding="utf-8").read()
        sections = localise_links(render_v3(body))
        tail = ""
    else:
        sections = render_sections(body, meta.get("numerals", "latin"))
        # The onward link belongs inside the final section, not adrift after it.
        tail = render_next(meta)
    if tail:
        sections = sections.rsplit("</section>", 1)
        sections = sections[0] + tail + "\n</section>" + sections[1]

    page = template
    # Escaped. Most of these land inside a content="" attribute, where one
    # quotation mark in a description would end the attribute early. Nothing in
    # the forty two pages carries one today, which is luck rather than design.
    for key in ("title", "description", "og_title", "og_description",
                "og_url", "kicker", "headline", "standfirst", "lang", "dir",
                "skip_text", "og_site_name", "og_image_alt"):
        page = page.replace("{{" + key + "}}",
                            html.escape(meta.get(key, ""), quote=True))
    page = page.replace("{{og_type}}", meta.get("og_type", "article"))
    # An optional head directive, used by one page. 404.html sets `refresh` so
    # that a reader who scanned a code we have no page for gets carried back to
    # the story rather than left on a dead end. It is a front matter key rather
    # than a hand written 404 page because template.tpl is the only place the
    # head gets assembled, and a second copy of that head would drift away from
    # this one the first time the stylesheet or the icons moved.
    refresh = meta.get("refresh", "")
    # The placeholder takes its own newline with it when there is nothing to
    # put there, so the forty five pages that do not use it come out exactly as
    # they did before this slot existed. That was the proof it was safe, since
    # git status showed no page changed at all when the slot went in.
    page = page.replace(
        "{{head_extra}}\n",
        f'<meta http-equiv="refresh" content="{html.escape(refresh, quote=True)}">\n'
        if refresh else "")
    # The declared size has to belong to the image the page actually points at.
    # It was hard coded at the card's 1200 by 630, and the two legal pages
    # point at a photograph that is 1500 by 1240.
    osize = image_size(meta.get("og_image", "")) or (1200, 630)
    page = page.replace("{{og_image_width}}", str(osize[0]))
    page = page.replace("{{og_image_height}}", str(osize[1]))
    page = page.replace("{{schema}}", render_schema(meta))
    page = page.replace("{{og_image_absolute}}", absolute(meta))
    page = page.replace("{{head_links}}", render_head_links(meta))
    page = page.replace("{{nav}}", render_nav_v3(meta) if v3 else render_nav(meta))
    page = page.replace("{{main_id}}", meta.get("main_id", "story"))
    # REDESIGN 2026. English and every v3 page use the new style.css. A
    # translation still in the old design keeps the classic stylesheet it was
    # laid out against, until its v3 translation replaces it.
    sheet = "style.css"
    if not v3 and meta["lang"] != "en":
        sheet = meta.get("classic_stylesheet", "style-classic.css")
    page = page.replace("{{stylesheet}}", sheet)
    # Like head_extra, the slot takes its newline with it when unused, so every
    # page without the key comes out byte identical.
    extra = meta.get("extra_stylesheet", "")
    page = page.replace(
        "{{extra_css}}\n",
        f'<link rel="stylesheet" href="{html.escape(extra, quote=True)}">\n'
        if extra else "")
    page = page.replace("{{video}}", render_video(meta))
    page = page.replace("{{sections}}", sections)
    page = page.replace("{{footer}}", render_footer(meta))

    out = os.path.join(HERE, meta["output"])
    open(out, "w", encoding="utf-8").write(page)
    return meta["output"]


def write_sitemap(site, pages):
    """One sitemap for every page the build just wrote.

    Written here rather than kept by hand because the page count is the
    language count times two plus the legal pages, and a list maintained by
    hand is a list that goes stale the first time a language is added.
    """
    base = site.get("site_url", "")
    if not base:
        return None
    urls = []
    for name in sorted(set(pages)):
        # The error page is built like any other so that it inherits the same
        # head, the same masthead and the same stylesheet, but it is not a
        # destination and a sitemap is a list of destinations. GitHub Pages
        # serves it with a real 404 status, so no crawler would keep it
        # anyway, and listing it only invites the question.
        if name == "404.html":
            continue
        loc = base if name == "index.html" else base + name
        urls.append(f"  <url><loc>{loc}</loc></url>")
    doc = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "\n".join(urls) + "\n</urlset>\n")
    open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8").write(doc)
    open(os.path.join(HERE, "robots.txt"), "w", encoding="utf-8").write(
        f"User-agent: *\nAllow: /\n\nSitemap: {base}sitemap.xml\n")
    return len(urls)


def main():
    template = open(TEMPLATE, encoding="utf-8").read()
    site = load_site()
    written, pages = [], []
    # Q47 pre-scan. Which file each markdown page writes, so alternates() and
    # the link and chart swaps know their siblings before the first page is
    # rendered. Two sources naming one output is an error, never a silent
    # overwrite, which is the trap when story-XX.md (old, index-XX.html) and
    # home-XX.md are both present.
    owner = {}
    for name in sorted(os.listdir(HERE)):
        if name.endswith(".md"):
            meta, _ = split_front_matter(open(os.path.join(HERE, name), encoding="utf-8").read())
            if meta and meta.get("output"):
                if meta["output"] in owner:
                    print(f"  {name} and {owner[meta['output']]} both write {meta['output']}",
                          file=sys.stderr)
                    return 1
                owner[meta["output"]] = name
    PAGES.clear()
    PAGES.update(owner)
    for name in sorted(os.listdir(HERE)):
        if name.endswith(".md"):
            result = build(os.path.join(HERE, name), template, site)
            if result:
                written.append(f"  {name} -> {result}")
                pages.append(result)
    if not written:
        print("no markdown pages found", file=sys.stderr)
        return 1
    print("\n".join(written))

    # Every declared language must have produced both of its pages. Without
    # this a markdown file that fails to parse, because of a BOM or a leading
    # blank line or a misspelt `output:`, is skipped in silence. The stale HTML
    # keeps being served, the sitemap shrinks to match, and the build still
    # exits 0 with nothing to say.
    expected = []
    # `stems:` in site.md names the pages every language must have. Q47 adds
    # beasts to it once the twenty story-XX pages are in (q47_integrate.py).
    for lang in languages(site):
        for stem in site.get("stems", "index beast").split():
            expected.append(page_file(stem, lang["suffix"]))
    missing = [p for p in expected if p not in pages]
    if missing:
        print(f"  {len(missing)} declared page(s) were not built: "
              f"{', '.join(missing)}", file=sys.stderr)
        return 1
    n = write_sitemap(site, pages)
    if n:
        print(f"  sitemap.xml -> {n} urls, robots.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
