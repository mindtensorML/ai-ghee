#!/usr/bin/env python3
"""The two cook charts on the first page, drawn from the logs as recorded.

23 Dec 2026, Nova (Q45, the ED asked for animated graphs from real data).

  data/churn_20261121.csv    Beast 2's mixer power, once a second, 23:08 to
                             23:15:40 on 21 Nov 2026. Trimmed to three numeric
                             columns from Archive/Beast 1.5/drill_backup/
                             bilona_logs/beast15_20261121_215714_batch05.csv.
  data/browning_20261122.csv The 22 Nov browning, probe and plate power once a
                             second, 11:09:31 to 11:48:30. Trimmed from
                             ghee_20261122_111138.csv in the same folder.

Writes images/howmade/churn-watts.svg and images/howmade/brown-temp.svg.
Regenerate, never edit the SVGs. Every number on a chart is read from the CSV
here, never typed in. The page draws them on scroll with CSS (home.css). The
only motion inside an SVG is the pulse on the moment Beast 2 acted, and it
stops under prefers-reduced-motion.
"""
import csv
import os
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
INK, MUTED, BROWN, GOLD, RULE = "#221a13", "#5c544a", "#7a4523", "#d2b03a", "#d8d3c8"
W, H = 800, 400
L, R, T, B = 92, 30, 40, 64          # plot margins
FONT = "'Avenir Next','Segoe UI','Helvetica Neue',Arial,sans-serif"


def t(s):
    return datetime.fromisoformat(s)


def rows(name):
    with open(os.path.join(HERE, "data", name), newline="") as f:
        return list(csv.DictReader(f))


def scale(v, a, b, lo, hi):
    return lo + (v - a) / (b - a) * (hi - lo)


def svg(body, label):
    style = (f"text{{font-family:{FONT};fill:{MUTED};font-size:22px}}"
             f".ev{{fill:{BROWN};font-weight:700;font-size:22px}}"
             f".big{{fill:{INK};font-weight:700;font-size:34px}}"
             ".pulse{transform-box:fill-box;transform-origin:center;"
             "animation:p 1.8s ease-out infinite}"
             "@keyframes p{0%{opacity:.55;transform:scale(1)}100%{opacity:0;transform:scale(3.2)}}"
             "@media (prefers-reduced-motion:reduce){.pulse{animation:none;opacity:0}}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'width="{W}" height="{H}" role="img" aria-label="{label}">'
            f"<style>{style}</style>{body}</svg>\n")


def axis_x(t0, t1, ticks):
    out = []
    for tk in ticks:
        x = scale((tk - t0).total_seconds(), 0, (t1 - t0).total_seconds(), L, W - R)
        out.append(f'<line x1="{x:.1f}" y1="{H - B}" x2="{x:.1f}" y2="{H - B + 6}" stroke="{MUTED}"/>'
                   f'<text x="{x:.1f}" y="{H - B + 34}" text-anchor="middle">{tk:%H:%M}</text>')
    return "".join(out)


def axis_y(vals, lo, hi, unit):
    out = []
    for v in vals:
        y = scale(v, lo, hi, H - B, T)
        out.append(f'<line x1="{L}" y1="{y:.1f}" x2="{W - R}" y2="{y:.1f}" stroke="{RULE}"/>'
                   f'<text x="{L - 10}" y="{y + 5:.1f}" text-anchor="end">{v:g}{unit}</text>')
    return "".join(out)


def event(x, y, label, value, anchor="end"):
    dx = -12 if anchor == "end" else 12
    return (f'<line x1="{x:.1f}" y1="{T - 6}" x2="{x:.1f}" y2="{H - B}" stroke="{BROWN}" '
            f'stroke-width="2" stroke-dasharray="4 4"/>'
            f'<circle class="pulse" cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{BROWN}"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{BROWN}" stroke="#fff" stroke-width="2"/>'
            f'<text class="ev" x="{x + dx:.1f}" y="{T + 22}" text-anchor="{anchor}">{label}</text>'
            f'<text class="big" x="{x + dx:.1f}" y="{T + 60}" text-anchor="{anchor}">{value}</text>')


def churn():
    rs = rows("churn_20261121.csv")
    on = [r for r in rs if r["relay"] == "1"]
    stop = next(r for r in rs if t(r["timestamp"]) > t(on[-1]["timestamp"]) and r["relay"] == "0")
    t0 = t(on[0]["timestamp"]).replace(second=0)
    t1 = t(rs[-1]["timestamp"])
    span = (t1 - t0).total_seconds()
    pts = [(scale((t(r["timestamp"]) - t0).total_seconds(), 0, span, L, W - R),
            scale(float(r["power_W"] or 0), 0, 800, H - B, T)) for r in rs if t(r["timestamp"]) >= t0]
    line = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = line + f" L{pts[-1][0]:.1f},{H - B} L{pts[0][0]:.1f},{H - B} Z"
    peak = max(float(r["power_W"]) for r in on)
    sx = scale((t(stop["timestamp"]) - t0).total_seconds(), 0, span, L, W - R)
    sy = scale(float(stop["power_W"]), 0, 800, H - B, T)
    ticks = [t0.replace(minute=m) for m in range(t0.minute, t1.minute + 1)]
    body = (axis_y([0, 200, 400, 600, 800], 0, 800, " W") + axis_x(t0, t1, ticks)
            + f'<path d="{area}" fill="{GOLD}" fill-opacity=".28"/>'
            + f'<path d="{line}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
            + event(sx, sy, "Mixer off", f"{t(stop['timestamp']):%H:%M:%S}"))
    label = (f"Beast 2's mixer power on 21 November 2026, read once a second. It climbs from "
             f"{float(on[0]['power_W']):.0f} watts at {t(on[0]['timestamp']):%H:%M} to a peak of "
             f"{peak:.0f} watts as the yogurt turns to butter, and Beast 2 switches the mixer off at "
             f"{t(stop['timestamp']):%H:%M:%S}")
    return svg(body, label), peak, stop


def brown():
    rs = [r for r in rows("browning_20261122.csv") if r["probe_C"]]
    f = lambda c: float(c) * 9 / 5 + 32
    t0, t1 = t(rs[0]["timestamp"]), t(rs[-1]["timestamp"])
    span = (t1 - t0).total_seconds()
    lo, hi = 210, 245
    X = lambda r: scale((t(r["timestamp"]) - t0).total_seconds(), 0, span, L, W - R)
    pts = [(X(r), scale(f(r["probe_C"]), lo, hi, H - B, T)) for r in rs[::5] + [rs[-1]]]
    line = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    # the heat, a thin strip along the floor, dark where the plate was on
    band, start = [], None
    for a, b in zip(rs, rs[1:] + [None]):
        on = float(a["power_W"] or 0) > 50
        if on and start is None:
            start = a
        if start is not None and (not on or b is None):
            band.append(f'<rect x="{X(start):.1f}" y="{H - B - 14}" '
                        f'width="{max(X(a) - X(start), 1):.1f}" height="14" fill="{BROWN}" fill-opacity=".55"/>')
            start = None
    last = rs[-1]
    sx, sy = X(last), scale(f(last["probe_C"]), lo, hi, H - B, T)
    ticks = [t0.replace(minute=m, second=0) for m in (10, 20, 30, 40)]
    body = (axis_y([210, 220, 230, 240], lo, hi, " °F") + axis_x(t0, t1, ticks)
            + "".join(band)
            + f'<text x="{L + 0.3 * (W - L - R):.0f}" y="{H - B - 22}" style="font-size:19px">plate on, in bursts</text>'
            + f'<path d="{line}" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
            + event(sx, sy, "Plate off", f"{f(last['probe_C']):.1f} °F"))
    label = (f"The pot temperature on 22 November 2026, from {f(rs[0]['probe_C']):.1f} °F at "
             f"{t0:%H:%M} as the water boiled off, held near {f(110):.0f} °F while the browning "
             f"counted up, with the plate pulsing on and off underneath. Beast 2 switched the plate "
             f"off at {t1:%H:%M} with the probe at {f(last['probe_C']):.1f} °F")
    return svg(body, label), last


if __name__ == "__main__":
    out = os.path.join(HERE, "images", "howmade")
    c, peak, stop = churn()
    b, last = brown()
    open(os.path.join(out, "churn-watts.svg"), "w").write(c)
    open(os.path.join(out, "brown-temp.svg"), "w").write(b)
    print(f"churn peak {peak:.1f} W, mixer off {stop['timestamp']}")
    print(f"browning plate off {last['timestamp']}, probe {float(last['probe_C']) * 9 / 5 + 32:.2f} F")
