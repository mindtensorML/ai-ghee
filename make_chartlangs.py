#!/usr/bin/env python3
"""The four drawn charts in every language that has a label table.

Q47, 23 Dec 2026 (Willa, Launch). Kiva decided the chart labels are
translated. The English charts stay the only drawings. This script reads each
generated English SVG and writes a twin per language with its words swapped,
so the line, the axes, every time and every reading are the same bytes as the
English file and nothing is ever drawn twice.

    python3 make_chartlangs.py            every charts/<code>.json
    python3 make_chartlangs.py fr ar      just those

Sources (generated, never edited by hand)
    images/churn.svg, images/churn-narrow.svg      redesign-2026/v2-tools/make_v2_charts.py
    images/foam.svg,  images/foam-narrow.svg       the same
    images/howmade/churn-watts.svg                 make_cookcharts.py
    images/howmade/brown-temp.svg                  make_cookcharts.py

Label table, charts/<code>.json, one flat object {"English": "translated"}.
A key is one visible English text node exactly as drawn (one tspan line of a
two line note is one node), or the SVG's aria-label, or the text of its
<title> or <desc>. A bare unit key ("W", "°F", "mA", "%") also translates the
unit inside axis labels such as "200 W", the number untouched. A key that is
missing falls back to English and is listed at the end, so an integrator can
see how complete each language is. The full key list is in
redesign-2026/translations/CHARTS-KEYS.md.

Writes churn-XX.svg, churn-XX-narrow.svg, foam-XX.svg, foam-XX-narrow.svg,
howmade/churn-watts-XX.svg and howmade/brown-temp-XX.svg. The `-narrow` twin
goes after the code because build.py finds a narrow twin by adding -narrow to
whatever path the page uses. build.py swaps a translated page's English chart
path for the -XX twin when it exists (local_chart), so translators keep the
master's image paths.

Right to left languages. A translated node holding Arabic script gets
direction="rtl" with its text-anchor mirrored (start and end swapped), so it
sits where the English sat and its punctuation lands on the correct side.
Numbers and times are never touched.

Run make_cookcharts.py (and make_v2_charts.py if those charts ever change)
first, then this, then build.py.
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TABLES = os.path.join(HERE, "charts")
SOURCES = ["images/churn.svg", "images/churn-narrow.svg",
           "images/foam.svg", "images/foam-narrow.svg",
           "images/howmade/churn-watts.svg", "images/howmade/brown-temp.svg"]
RTL_SCRIPT = re.compile("[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufeff]")
# English that changed after the translators mapped it. A table keyed on the
# old English still works. 23 Dec 2026, foam.svg re-credited from Beast 1.5 to
# Beast 2 (the 22 Nov cook is Beast 2's, the ru translator caught it). A
# translation found under an old key is used as it is, so the integrator must
# check it names Beast 2 (q47_integrate.py greps for it).
ALIASES = {
    "Beast 2, foam and heat on 22 November": ["Beast 1.5, foam and heat on 22 November"],
}
FOAM_DESC_NEW = "Beast 2 on 22 November 2026, "
FOAM_DESC_OLD = "Beast 1.5 on 22 November 2026, "
UNIT = re.compile(r"^(?P<num>[\d.,:]+)(?P<sp>\s?)(?P<unit>W|°F|mA|%)$")


def target(src, code):
    stem, _, ext = src.rpartition(".")
    if stem.endswith("-narrow"):
        return f"{stem[:-7]}-{code}-narrow.{ext}"
    return f"{stem}-{code}.{ext}"


def esc(s, attr=False):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return s.replace('"', "&quot;") if attr else s


class Table:
    def __init__(self, code, table):
        self.code = code
        self.t = {k.strip(): v for k, v in table.items() if isinstance(v, (str, list))}
        self.missing, self.used, self.aliased = [], set(), []

    def get(self, english):
        key = english.strip()
        olds = ALIASES.get(key, [])
        if key.startswith(FOAM_DESC_NEW):
            olds = olds + [FOAM_DESC_OLD + key[len(FOAM_DESC_NEW):]]
        if key not in self.t:
            for old in olds:
                if old in self.t:
                    self.t[key] = self.t.pop(old)
                    self.aliased.append(old[:60])
                    break
        if key in self.t and isinstance(self.t[key], str) and self.t[key].strip():
            self.used.add(key)
            return self.t[key].strip()
        m = UNIT.match(key)
        if m:
            unit = self.t.get(m.group("unit"))
            if isinstance(unit, str) and unit.strip():
                self.used.add(m.group("unit"))
                return f'{m.group("num")}{m.group("sp")}{unit.strip()}'
            return english            # numbers and units stay as recorded
        if re.fullmatch(r"[\d.,:%\s]+", key):
            return english
        if key not in self.missing:
            self.missing.append(key)
        return english


def split_lines(text, n):
    """A whole-note translation spread over the note's n lines."""
    if n == 1:
        return [text]
    words = text.split()
    if len(words) < n:
        return words + [""] * (n - len(words))
    out, total = [], len(text)
    for i in range(n - 1):
        goal = total * (i + 1) / n
        acc, k = 0, 0
        rest = words[:]
        while rest and acc + len(rest[0]) <= goal - sum(len(x) + 1 for x in out):
            acc += len(rest.pop(0)) + 1
            k += 1
        k = max(1, k)
        out.append(" ".join(words[:k]))
        words = words[k:]
    out.append(" ".join(words))
    return out


def mirror(attrs):
    m = re.search(r'text-anchor="(start|middle|end)"', attrs)
    now = m.group(1) if m else "start"
    flip = {"start": "end", "end": "start", "middle": "middle"}[now]
    if m:
        attrs = attrs.replace(m.group(0), f'text-anchor="{flip}"')
    else:
        attrs += f' text-anchor="{flip}"'
    return attrs + ' direction="rtl"'


def translate_text(m, tab):
    attrs, inner = m.group(1), m.group(2)
    spans = re.findall(r"(<tspan\b[^>]*>)([^<]*)</tspan>", inner)
    if spans:
        lines = [html.unescape(t) for _, t in spans]
        whole = " ".join(l.strip() for l in lines)
        if whole.strip() in tab.t and len(lines) > 1 and not all(l.strip() in tab.t for l in lines):
            v = tab.t[whole.strip()]
            tab.used.add(whole.strip())
            new = v if isinstance(v, list) else (v.split("\n") if "\n" in v else split_lines(v, len(lines)))
            new = (new + [""] * len(lines))[:len(lines)]
        else:
            new = [tab.get(l) for l in lines]
        body = "".join(f"{o}{esc(n)}</tspan>" for (o, _), n in zip(spans, new))
        rtl = any(RTL_SCRIPT.search(n) for n in new)
    else:
        text = html.unescape(inner)
        new = tab.get(text)
        body = esc(new)
        rtl = bool(RTL_SCRIPT.search(new))
    if rtl:
        attrs = mirror(attrs)
    return f"<text{attrs}>{body}</text>"


def translate(svg, code, tab):
    svg = re.sub(r"<text\b([^>]*)>(.*?)</text>", lambda m: translate_text(m, tab), svg, flags=re.S)
    svg = re.sub(r'aria-label="([^"]*)"',
                 lambda m: f'aria-label="{esc(tab.get(html.unescape(m.group(1))), attr=True)}"', svg, count=1)
    for tag in ("title", "desc"):
        svg = re.sub(rf"(<{tag}\b[^>]*>)(.*?)(</{tag}>)",
                     lambda m: m.group(1) + esc(tab.get(html.unescape(m.group(2)))) + m.group(3),
                     svg, count=1, flags=re.S)
    # the language, so a CJK label gets the right glyphs
    svg = re.sub(r"^<svg\b", f'<svg lang="{code}"', svg, count=1)
    return svg


def main(codes):
    if not os.path.isdir(TABLES):
        print("no charts/ folder, nothing to do")
        return 0
    found = sorted(f[:-5] for f in os.listdir(TABLES) if f.endswith(".json"))
    codes = codes or found
    status = 0
    for code in codes:
        path = os.path.join(TABLES, f"{code}.json")
        if not os.path.exists(path):
            print(f"  {code}: no charts/{code}.json", file=sys.stderr)
            status = 1
            continue
        try:
            tab = Table(code, json.load(open(path, encoding="utf-8")))
        except (ValueError, AttributeError) as e:
            print(f"  {code}: charts/{code}.json is not a flat JSON object ({e})", file=sys.stderr)
            status = 1
            continue
        for src in SOURCES:
            svg = open(os.path.join(HERE, src), encoding="utf-8").read()
            out = target(src, code)
            open(os.path.join(HERE, out), "w", encoding="utf-8").write(translate(svg, code, tab))
        unused = sorted(set(tab.t) - tab.used)
        print(f"  {code}: {len(SOURCES)} charts, {len(tab.used)} keys used, "
              f"{len(tab.missing)} missing (English kept)"
              + (f", {len(unused)} unused" if unused else ""))
        for k in tab.aliased:
            print(f"      old key  {k}... (English changed, check the translation names Beast 2)")
        for k in tab.missing:
            print(f"      missing  {k[:90]}")
        for k in unused:
            print(f"      unused   {k[:90]}")
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
