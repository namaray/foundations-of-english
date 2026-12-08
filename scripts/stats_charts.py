"""Generate theme-aware SVG charts (pie, bar, line, histogram, ogive, skew sketch) for statistics pages.

Usage: put <!--CHART:id--> placeholders in a template, define the chart in CHARTS, then run
    python3 scripts/stats_charts.py template.md=src/content/docs/.../page.md
"""
import math
from html import escape


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def figure(svg, caption, legend=None, min_width=420):
    leg = ""
    if legend:
        leg = '<ul class="dg-legend">' + "".join(
            f'<li><span class="dg-swatch {c}"></span>{escape(t)}</li>' for c, t in legend) + "</ul>"
    return (f'<figure class="diagram">{svg.replace("STYLE_MIN", f"--dg-min:{min_width}px")}{leg}'
            f'<figcaption>{escape(caption)}</figcaption></figure>')


def svg_open(w, h, ident, title):
    return (f'<svg style="STYLE_MIN" class="dg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{ident}-t">'
            f'<title id="{ident}-t">{escape(title)}</title>')


def smooth(pts):
    """Catmull-Rom spline through points -> SVG path d."""
    d = f"M{f(pts[0][0])},{f(pts[0][1])}"
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(p2[0])},{f(p2[1])}"
    return d


def pie(ident, title, data, caption):
    """data: [(label, value)] -> pie with % labels (no angles)."""
    total = sum(v for _, v in data)
    w, h, cx, cy, r = 600, 300, 150, 150, 125
    out = [svg_open(w, h, ident, title)]
    a0 = -math.pi / 2
    legend_rows = []
    for i, (lab, v) in enumerate(data):
        frac = v / total
        a1 = a0 + frac * 2 * math.pi
        x0, y0 = cx + r * math.cos(a0), cy + r * math.sin(a0)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        large = 1 if frac > 0.5 else 0
        cls = f"ch-{i % 6 + 1}"
        out.append(f'<path class="{cls} ch-slice" d="M{cx},{cy} L{f(x0)},{f(y0)} A{r},{r} 0 {large} 1 {f(x1)},{f(y1)} Z"/>')
        am = (a0 + a1) / 2
        lx, ly = cx + r * 0.64 * math.cos(am), cy + r * 0.64 * math.sin(am)
        pct = frac * 100
        out.append(f'<text class="ch-lbl" x="{f(lx)}" y="{f(ly)}" text-anchor="middle">{pct:.2f}%</text>'
                   if pct < 10 else
                   f'<text class="ch-lbl" x="{f(lx)}" y="{f(ly)}" text-anchor="middle">{pct:.2f}%</text>')
        legend_rows.append((cls, lab, v, pct))
        a0 = a1
    # legend on the right
    ly = 150 - len(data) * 28 / 2 + 14
    for cls, lab, v, pct in legend_rows:
        out.append(f'<rect class="{cls}" x="320" y="{f(ly - 9)}" width="18" height="18" rx="3"/>')
        out.append(f'<text x="346" y="{f(ly)}">{escape(str(lab))}</text>')
        out.append(f'<text class="dg-t-muted" x="585" y="{f(ly)}" text-anchor="end">{v} · {pct:.2f}%</text>')
        ly += 28
    out.append("</svg>")
    return figure("".join(out), caption, min_width=460)


class Axes:
    def __init__(self, w, h, x0, x1, y0, y1, left=56, right=20, top=20, bottom=46):
        self.w, self.h = w, h
        self.L, self.R, self.T, self.B = left, w - right, top, h - bottom
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1

    def X(self, v):
        return self.L + (v - self.x0) / (self.x1 - self.x0) * (self.R - self.L)

    def Y(self, v):
        return self.B - (v - self.y0) / (self.y1 - self.y0) * (self.B - self.T)

    def frame(self, yticks, xticks=None, xlabel="", ylabel="", xtick_labels=None):
        o = []
        for t in yticks:
            o.append(f'<line class="ch-grid" x1="{self.L}" y1="{f(self.Y(t))}" x2="{self.R}" y2="{f(self.Y(t))}"/>')
            o.append(f'<text class="ch-small" x="{self.L - 8}" y="{f(self.Y(t))}" text-anchor="end">{f(t)}</text>')
        o.append(f'<path class="ch-axis" d="M{self.L},{self.T - 6} L{self.L},{self.B} L{self.R + 6},{self.B}"/>')
        if xticks is not None:
            for i, t in enumerate(xticks):
                lab = xtick_labels[i] if xtick_labels else f(t)
                o.append(f'<line class="ch-axis" x1="{f(self.X(t))}" y1="{self.B}" x2="{f(self.X(t))}" y2="{self.B + 5}"/>')
                o.append(f'<text class="ch-small" x="{f(self.X(t))}" y="{self.B + 18}" text-anchor="middle">{escape(str(lab))}</text>')
        if xlabel:
            o.append(f'<text class="dg-t-muted" x="{f((self.L + self.R) / 2)}" y="{self.h - 6}" text-anchor="middle">{escape(xlabel)}</text>')
        if ylabel:
            o.append(f'<text class="dg-t-muted" transform="translate(14,{f((self.T + self.B) / 2)}) rotate(-90)" text-anchor="middle">{escape(ylabel)}</text>')
        return "".join(o)


def bar(ident, title, cats, vals, caption, ymax, ystep, xlabel="", ylabel="Frequency", colored=True):
    n = len(cats)
    ax = Axes(600, 300, 0, n, 0, ymax)
    o = [svg_open(600, 300, ident, title), ax.frame([i * ystep for i in range(int(ymax / ystep) + 1)], xlabel=xlabel, ylabel=ylabel)]
    bw = (ax.R - ax.L) / n * 0.6
    for i, (c, v) in enumerate(zip(cats, vals)):
        cxm = ax.X(i + 0.5)
        cls = f"ch-{i % 6 + 1}" if colored else "ch-bar"
        o.append(f'<rect class="{cls}" x="{f(cxm - bw / 2)}" y="{f(ax.Y(v))}" width="{f(bw)}" height="{f(ax.B - ax.Y(v))}" rx="2"/>')
        o.append(f'<text class="ch-small" x="{f(cxm)}" y="{f(ax.Y(v) - 9)}" text-anchor="middle">{f(v)}</text>')
        o.append(f'<text class="ch-small" x="{f(cxm)}" y="{ax.B + 18}" text-anchor="middle">{escape(str(c))}</text>')
    o.append("</svg>")
    return figure("".join(o), caption)


def line(ident, title, cats, series, caption, ymin, ymax, ystep, xlabel="", ylabel="", legend=None, point_labels=True):
    """series: [(class_index, label, values)]"""
    n = len(cats)
    ax = Axes(600, 300, -0.5, n - 0.5, ymin, ymax)
    o = [svg_open(600, 300, ident, title),
         ax.frame([ymin + i * ystep for i in range(int((ymax - ymin) / ystep) + 1)], xticks=list(range(n)),
                  xtick_labels=cats, xlabel=xlabel, ylabel=ylabel)]
    for k, lab, vals in series:
        pts = [(ax.X(i), ax.Y(v)) for i, v in enumerate(vals)]
        o.append(f'<polyline class="ch-s{k}" points="{" ".join(f"{f(x)},{f(y)}" for x, y in pts)}"/>')
        for (x, y), v in zip(pts, vals):
            o.append(f'<circle class="ch-{k}" cx="{f(x)}" cy="{f(y)}" r="4.5"/>')
            if point_labels:
                o.append(f'<text class="ch-small" x="{f(x)}" y="{f(y - 11)}" text-anchor="middle">{f(v)}</text>')
    o.append("</svg>")
    leg = [(f"ch-{k}", lab) for k, lab, _ in series] if len(series) > 1 else None
    return figure("".join(o), caption, legend=leg)


def hbar(ident, title, cats, vals, caption, xmax, xstep, xlabel="", ylabel="", stacked_series=None):
    """Horizontal bars. If stacked_series=[(k,label,vals)], draws sub-divided horizontal bars."""
    n = len(cats)
    w, h = 600, 60 + n * 46
    L, R, T, B = 110, w - 24, 16, h - 44
    X = lambda v: L + v / xmax * (R - L)
    o = [svg_open(w, h, ident, title)]
    t = 0
    while t <= xmax + 1e-9:
        o.append(f'<line class="ch-grid" x1="{f(X(t))}" y1="{T}" x2="{f(X(t))}" y2="{B}"/>')
        o.append(f'<text class="ch-small" x="{f(X(t))}" y="{B + 18}" text-anchor="middle">{f(t)}</text>')
        t += xstep
    o.append(f'<path class="ch-axis" d="M{L},{T - 6} L{L},{B} L{R + 6},{B}"/>')
    band = (B - T) / n
    bh = band * 0.56
    for i, c in enumerate(cats):
        yc = T + band * (i + 0.5)
        o.append(f'<text class="ch-small" x="{L - 8}" y="{f(yc)}" text-anchor="end">{escape(str(c))}</text>')
        if stacked_series:
            acc = 0
            for k, lab, vs in stacked_series:
                v = vs[i]
                o.append(f'<rect class="ch-{k}" x="{f(X(acc))}" y="{f(yc - bh / 2)}" width="{f(X(acc + v) - X(acc))}" height="{f(bh)}"/>')
                if X(acc + v) - X(acc) > 22:
                    o.append(f'<text class="ch-lbl" x="{f((X(acc) + X(acc + v)) / 2)}" y="{f(yc)}" text-anchor="middle">{f(v)}</text>')
                acc += v
            o.append(f'<text class="ch-small" x="{f(X(acc) + 6)}" y="{f(yc)}">{f(acc)}</text>')
        else:
            v = vals[i]
            o.append(f'<rect class="ch-{i % 6 + 1}" x="{L}" y="{f(yc - bh / 2)}" width="{f(X(v) - L)}" height="{f(bh)}" rx="2"/>')
            o.append(f'<text class="ch-small" x="{f(X(v) + 6)}" y="{f(yc)}">{f(v)}</text>')
    if xlabel:
        o.append(f'<text class="dg-t-muted" x="{f((L + R) / 2)}" y="{h - 6}" text-anchor="middle">{escape(xlabel)}</text>')
    if ylabel:
        o.append(f'<text class="dg-t-muted" transform="translate(14,{f((T + B) / 2)}) rotate(-90)" text-anchor="middle">{escape(ylabel)}</text>')
    o.append("</svg>")
    leg = [(f"ch-{k}", lab) for k, lab, _ in stacked_series] if stacked_series else None
    return figure("".join(o), caption, legend=leg)


def multibar(ident, title, cats, series, caption, ymax, ystep, xlabel="", ylabel="", stacked=False):
    """Vertical multiple (grouped) bars, or sub-divided (stacked) bars if stacked=True."""
    n = len(cats)
    ax = Axes(600, 300, 0, n, 0, ymax)
    o = [svg_open(600, 300, ident, title), ax.frame([i * ystep for i in range(int(ymax / ystep) + 1)], xlabel=xlabel, ylabel=ylabel)]
    band = (ax.R - ax.L) / n
    for i, c in enumerate(cats):
        x0 = ax.L + band * i
        o.append(f'<text class="ch-small" x="{f(x0 + band / 2)}" y="{ax.B + 18}" text-anchor="middle">{escape(str(c))}</text>')
        if stacked:
            bw = band * 0.5
            acc = 0
            for k, lab, vs in series:
                v = vs[i]
                o.append(f'<rect class="ch-{k}" x="{f(x0 + band / 2 - bw / 2)}" y="{f(ax.Y(acc + v))}" width="{f(bw)}" height="{f(ax.Y(acc) - ax.Y(acc + v))}"/>')
                if ax.Y(acc) - ax.Y(acc + v) > 16:
                    o.append(f'<text class="ch-lbl" x="{f(x0 + band / 2)}" y="{f((ax.Y(acc) + ax.Y(acc + v)) / 2)}" text-anchor="middle">{f(v)}</text>')
                acc += v
            o.append(f'<text class="ch-small" x="{f(x0 + band / 2)}" y="{f(ax.Y(acc) - 9)}" text-anchor="middle">{f(acc)}</text>')
        else:
            m = len(series)
            bw = band * 0.78 / m
            start = x0 + band * 0.11
            for j, (k, lab, vs) in enumerate(series):
                v = vs[i]
                bx = start + j * bw
                o.append(f'<rect class="ch-{k}" x="{f(bx)}" y="{f(ax.Y(v))}" width="{f(bw - 2)}" height="{f(ax.B - ax.Y(v))}" rx="1.5"/>')
                o.append(f'<text class="ch-small" x="{f(bx + (bw - 2) / 2)}" y="{f(ax.Y(v) - 7)}" text-anchor="middle">{f(v)}</text>')
    o.append("</svg>")
    return figure("".join(o), caption, legend=[(f"ch-{k}", lab) for k, lab, _ in series])


def histogram(ident, title, bounds, freqs, caption, ymax, ystep, xlabel, ylabel="Frequency",
              polygon=False, curve=False, bars=True, mode_build=None, xlim=None):
    width = bounds[1] - bounds[0]
    lo, hi = (bounds[0] - width, bounds[-1] + width) if xlim is None else xlim
    ax = Axes(600, 320, lo, hi, 0, ymax)
    o = [svg_open(600, 320, ident, title),
         ax.frame([i * ystep for i in range(int(ymax / ystep) + 1)], xticks=bounds, xlabel=xlabel, ylabel=ylabel)]
    if bars:
        for a, b, fr in zip(bounds[:-1], bounds[1:], freqs):
            o.append(f'<rect class="ch-bar" x="{f(ax.X(a))}" y="{f(ax.Y(fr))}" width="{f(ax.X(b) - ax.X(a))}" height="{f(ax.B - ax.Y(fr))}"/>')
            ty = ax.Y(fr) + 16 if (polygon or mode_build) else ax.Y(fr) - 8
            o.append(f'<text class="ch-small" x="{f((ax.X(a) + ax.X(b)) / 2)}" y="{f(ty)}" text-anchor="middle">{f(fr)}</text>')
    mids = [(a + b) / 2 for a, b in zip(bounds[:-1], bounds[1:])]
    pts = [(bounds[0] - width / 2, 0)] + list(zip(mids, freqs)) + [(bounds[-1] + width / 2, 0)]
    P = [(ax.X(x), ax.Y(y)) for x, y in pts]
    if polygon:
        o.append(f'<polyline class="ch-s3" points="{" ".join(f"{f(x)},{f(y)}" for x, y in P)}"/>')
        for x, y in P:
            o.append(f'<circle class="ch-3" cx="{f(x)}" cy="{f(y)}" r="4"/>')
    if curve:
        o.append(f'<path class="ch-s4" d="{smooth(P)}" style="stroke-dasharray:7 4"/>')
    if mode_build:
        i = mode_build  # index of modal class
        a, b = bounds[i], bounds[i + 1]
        f0, f1, f2 = freqs[i - 1], freqs[i], freqs[i + 1]
        # lines: top-left of modal -> top-left of next ; top-right of modal -> top-right of previous
        A = (ax.X(a), ax.Y(f1)); Bp = (ax.X(b), ax.Y(f1))
        Cn = (ax.X(b), ax.Y(f2)); Dp = (ax.X(a), ax.Y(f0))
        o.append(f'<line class="ch-s4" x1="{f(A[0])}" y1="{f(A[1])}" x2="{f(Cn[0])}" y2="{f(Cn[1])}"/>')
        o.append(f'<line class="ch-s4" x1="{f(Bp[0])}" y1="{f(Bp[1])}" x2="{f(Dp[0])}" y2="{f(Dp[1])}"/>')
        mo = a + (f1 - f0) / ((f1 - f0) + (f1 - f2)) * (b - a)
        # intersection y
        t = (ax.X(mo) - A[0]) / (Cn[0] - A[0])
        iy = A[1] + t * (Cn[1] - A[1])
        o.append(f'<line class="ch-read" x1="{f(ax.X(mo))}" y1="{f(iy)}" x2="{f(ax.X(mo))}" y2="{ax.B}"/>')
        o.append(f'<text class="ch-red" x="{f(ax.X(mo))}" y="{ax.B - 6}" text-anchor="start" dx="4">Mo ≈ {mo:.2f}</text>')
    o.append("</svg>")
    leg = []
    if bars:
        leg.append(("plain", "histogram"))
    if polygon:
        leg.append(("ch-3", "frequency polygon"))
    if curve:
        leg.append(("ch-4", "frequency curve (smooth, dashed)"))
    if mode_build:
        leg = [("plain", "histogram"), ("ch-4", "crossing lines locate the mode")]
    return figure("".join(o), caption, legend=leg)


def ogive(ident, title, pts, caption, ymax, ystep, xlabel, xticks, readings=(), ylabel="Cumulative frequency", straight=False):
    """pts: [(upper boundary, cf)]; readings: [(cf, x, label)] dashed read-off lines."""
    lo, hi = pts[0][0], pts[-1][0]
    ax = Axes(600, 320, lo, hi + (hi - lo) * 0.03, 0, ymax)
    o = [svg_open(600, 320, ident, title),
         ax.frame([i * ystep for i in range(int(ymax / ystep) + 1)], xticks=xticks, xlabel=xlabel, ylabel=ylabel)]
    P = [(ax.X(x), ax.Y(y)) for x, y in pts]
    if straight:
        o.append(f'<polyline class="ch-s1" points="{" ".join(f"{f(x)},{f(y)}" for x, y in P)}"/>')
    else:
        o.append(f'<path class="ch-s1" d="{smooth(P)}"/>')
    for (x, y), (vx, vy) in zip(P, pts):
        o.append(f'<circle class="ch-1" cx="{f(x)}" cy="{f(y)}" r="4"/>')
        if vy == 0:
            continue
        o.append(f'<text class="ch-small" x="{f(x - 6)}" y="{f(y - 10)}" text-anchor="end">{f(vy)}</text>')
    for cf, xv, lab in readings:
        o.append(f'<polyline class="ch-read" points="{ax.L},{f(ax.Y(cf))} {f(ax.X(xv))},{f(ax.Y(cf))} {f(ax.X(xv))},{ax.B}"/>')
        o.append(f'<text class="ch-red" x="{f(ax.X(xv) + 4)}" y="{ax.B - 8}">{escape(lab)}</text>')
    o.append("</svg>")
    return figure("".join(o), caption)


def skew(ident, title, kind, caption, labels=None):
    """kind: 'positive' | 'negative' | 'symmetric'; labels: dict of name->position 0..1 overrides."""
    w, h = 560, 230
    o = [svg_open(w, h, ident, title)]
    base = 190
    xs = [40 + i * 4 for i in range(121)]
    ys = []
    for i in range(121):
        t = i / 120
        if kind == "symmetric":
            v = math.exp(-((t - 0.5) ** 2) / 0.02)
        elif kind == "positive":
            v = (t ** 1.6) * math.exp(-t * 6.5) * 60
        else:
            s = 1 - t
            v = (s ** 1.6) * math.exp(-s * 6.5) * 60
        ys.append(v)
    m = max(ys)
    pts = [(x, base - y / m * 140) for x, y in zip(xs, ys)]
    o.append(f'<line class="ch-axis" x1="30" y1="{base}" x2="{w - 20}" y2="{base}"/>')
    o.append(f'<polyline class="ch-s1" points="{" ".join(f"{f(x)},{f(y)}" for x, y in pts)}"/>')
    peak = xs[ys.index(m)]
    if kind == "symmetric":
        marks = [(peak, "Mean = Median = Mode")]
    elif kind == "positive":
        marks = [(peak, "Mode"), (peak + 34, "Median"), (peak + 70, "Mean")]
    else:
        marks = [(peak - 70, "Mean"), (peak - 34, "Median"), (peak, "Mode")]
    for x, lab in marks:
        yv = min(range(len(xs)), key=lambda k: abs(xs[k] - x))
        o.append(f'<line class="ch-read" x1="{f(x)}" y1="{f(pts[yv][1])}" x2="{f(x)}" y2="{base}"/>')
        o.append(f'<text class="ch-small" x="{f(x)}" y="{base + 18}" text-anchor="middle">{lab}</text>')
    name = {"positive": "Positively skewed (tail to the right)", "negative": "Negatively skewed (tail to the left)",
            "symmetric": "Symmetric"}[kind]
    o.append(f'<text class="dg-t-strong" x="{w / 2}" y="22" text-anchor="middle">{name}</text>')
    o.append("</svg>")
    return figure("".join(o), caption, min_width=400)


CHARTS = {}

# ---------- Q6 ----------
ages = ["20–29", "30–39", "40–49", "50–59", "60–69", "70–79"]
q6f = [8, 9, 7, 11, 6, 4]
CHARTS["q6-pie"] = pie("q6pie", "Pie chart of employees' ages", list(zip(ages, q6f)),
                       "Pie chart of the age distribution (N = 45). Each slice shows its percentage of the total.")
q6b = [19.5, 29.5, 39.5, 49.5, 59.5, 69.5, 79.5]
CHARTS["q6-hist"] = histogram("q6hist", "Histogram, frequency polygon and frequency curve of ages", q6b, q6f,
                              "Histogram on the class boundaries, with the frequency polygon (joining the midpoints) and the smooth frequency curve.",
                              12, 2, "Age (years), class boundaries", polygon=True, curve=True)
CHARTS["q6-ogive"] = ogive("q6og", "Ogive of ages", list(zip(q6b, [0, 8, 17, 24, 35, 41, 45])),
                           "Less-than ogive: cumulative frequency plotted at each upper class boundary.", 50, 10,
                           "Age (years), upper class boundaries", q6b)

# ---------- Q7 ----------
cols = ["Red", "Green", "Blue", "Yellow", "Orange"]
q7 = [8, 12, 9, 5, 6]
CHARTS["q7-pie"] = pie("q7pie", "Pie chart of favourite colours", list(zip(cols, q7)), "Pie chart of favourite colours (N = 40).")
CHARTS["q7-bar"] = bar("q7bar", "Bar graph of favourite colours", cols, q7, "Bar graph: one separate bar per colour, with gaps between bars.", 14, 2, "Favourite colour", "No. of students")
CHARTS["q7-line"] = line("q7line", "Line graph of favourite colours", cols, [(1, "Students", q7)], "Line graph: the frequencies of the colours joined by straight lines.", 0, 14, 2, "Favourite colour", "No. of students")

# ---------- Q9 ----------
CHARTS["q9-line"] = line("q9line", "Part-time and full-time students 2015–2019", ["2015", "2016", "2017", "2018", "2019"],
                         [(1, "Part-time", [75, 65, 70, 80, 90]), (4, "Full-time", [80, 90, 85, 75, 85])],
                         "Double line graph of part-time and full-time students.", 60, 95, 5, "Year", "No. of students")

# ---------- Q12 ----------
q12b = [10, 15, 20, 25, 30, 35, 40]
q12f = [20, 25, 30, 15, 10, 5]
CHARTS["q12-poly"] = histogram("q12poly", "Frequency polygon and curve for Q12", q12b, q12f,
                               "The histogram with its frequency polygon (straight lines through the midpoints, closed at 7.5 and 42.5) and frequency curve.",
                               35, 5, "Class interval", polygon=True, curve=True)

# ---------- Q13 ----------
w13 = ["20–29", "30–39", "40–49", "50–59", "60–69", "70–79"]
q13 = [10, 18, 22, 25, 16, 9]
CHARTS["q13-pie"] = pie("q13pie", "Pie chart of students' weights", list(zip(w13, q13)), "Pie chart of the weight distribution (N = 100), so each frequency is already a percentage.")

# ---------- Q15, Q16 ----------
CHARTS["q15-skew"] = skew("q15sk", "Negatively skewed curve", "negative", "Rough sketch: mean (65.2) < median (67.5), so the tail stretches to the left.")
CHARTS["q16-bar"] = bar("q16bar", "Dropped calls per day", ["0", "1", "2", "3", "4", "5"], [3, 5, 7, 3, 1, 1],
                        "Bar graph of the frequency distribution. The peak is at 2 dropped calls, with a short tail at 4 and 5.", 8, 1, "Dropped calls per day (x)", "Frequency (f)", colored=False)

# ---------- Q17 ----------
q17b = [30, 40, 50, 60, 70, 80, 90]
q17f = [2, 4, 7, 12, 9, 6]
CHARTS["q17-mode"] = histogram("q17mode", "Locating the mode from the histogram", q17b, q17f,
                               "Mode from the histogram: join the top corners of the modal bar to the adjacent bars' corners; the crossing point drops onto Mo ≈ 66.25.",
                               14, 2, "Distance (km)", mode_build=3)
CHARTS["q17-ogive"] = ogive("q17og", "Locating the median from the ogive", list(zip(q17b, [0, 2, 6, 13, 25, 34, 40])),
                            "Median from the ogive: go across from N/2 = 20 to the curve, then down to Me ≈ 65.8.", 40, 5,
                            "Distance (km), upper class boundaries", q17b, readings=[(20, 65.83, "Me ≈ 65.8")])
CHARTS["q17-skew"] = skew("q17sk", "Negatively skewed curve", "negative", "Rough sketch: mean (65) < median (65.83) < mode (66.25), so it is slightly negatively skewed.")

# ---------- Q21 ----------
q21pts = [(0, 0), (10, 4), (15, 8), (20, 16), (25, 40), (30, 85), (35, 102), (40, 112), (45, 117), (50, 120)]
CHARTS["q21-ogive"] = ogive("q21og", "Reading quartiles from the ogive", q21pts,
                            "Redrawn from the question's graph. Read across from CF = 30 (Q1), 60 (Q2) and 90 (Q3), then down to the time axis.",
                            120, 20, "Time (seconds)", [0, 10, 20, 30, 40, 50],
                            readings=[(30, 23.7, "Q1"), (60, 26.3, "Q2"), (90, 31.1, "Q3")])
CHARTS["q21-skew"] = skew("q21sk", "Positively skewed curve", "positive", "Rough sketch: mean (26.92) > median (26.38) > mode (25.76), so it is positively skewed.")

# ---------- Q22 ----------
CHARTS["q22-skew"] = skew("q22sk", "Negatively skewed curve", "negative", "Mean (30.8) < median (31.35) < mode (32.7): negatively skewed.")
CHARTS["sym"] = skew("symsk", "Symmetric curve", "symmetric", "Symmetric: mean = median = mode.")
CHARTS["pos"] = skew("possk", "Positively skewed curve", "positive", "Positively skewed: mode < median < mean.")
CHARTS["neg"] = skew("negsk", "Negatively skewed curve", "negative", "Negatively skewed: mean < median < mode.")


# ---------- Lecture note 2: frequency distribution and graphs ----------
CHARTS["s2-pie"] = pie("s2pie", "Pie chart of daily activities", [("Sleeping", 34), ("School", 25), ("TV", 8), ("Playing", 8), ("Music", 25)],
                       "Pie diagram in percentages: each slice = value ÷ total × 100%.")
CHARTS["s2-line"] = line("s2line", "Annual profit percentage 1995–2000", ["1995", "1996", "1997", "1998", "1999", "2000"],
                         [(5, "% profit", [40, 55, 45, 65, 70, 60])], "Simple line graph (historigram): time on the X-axis, values on the Y-axis.",
                         30, 80, 10, "Years", "% Profit")
mk_b = [30, 40, 50, 60, 70, 80, 90]
mk_f = [12, 18, 25, 15, 10, 8]
CHARTS["s2-hist"] = histogram("s2hist", "Histogram of marks", mk_b, mk_f, "Histogram of marks (N = 88): rectangles on the class intervals, with no gaps.",
                              30, 5, "Marks")
CHARTS["s2-unequal"] = histogram("s2uneq", "Histogram with unequal classes", [0, 10, 20, 30, 40, 70, 80, 100], [20, 32, 8, 2, 20, 35, 5],
                                 "Unequal classes: 40–70 is drawn at height 20 (not 60) and 80–100 at height 5 (not 10), so each area matches its frequency.",
                                 40, 5, "Class intervals", xlim=(0, 105))
CHARTS["s2-poly"] = histogram("s2poly", "Frequency polygon and curve of marks", mk_b, mk_f,
                              "Frequency polygon (midpoints joined, closed at 25 and 95) and the smooth frequency curve.",
                              30, 5, "Marks", polygon=True, curve=True)
CHARTS["s2-ogive"] = ogive("s2og", "Ogive of weights", list(zip([19.5, 29.5, 39.5, 49.5, 59.5, 69.5, 79.5], [0, 10, 28, 50, 75, 91, 100])),
                           "Ogive of 100 students' weights: C.F. plotted against upper class boundaries.", 100, 10,
                           "Weight (kg), upper class boundaries", [19.5, 29.5, 39.5, 49.5, 59.5, 69.5, 79.5])
ex_cls = ["65–84", "85–104", "105–124", "125–144", "145–164", "165–184", "185–204"]
ex_f = [9, 10, 17, 10, 5, 4, 5]
ex_b = [64.5, 84.5, 104.5, 124.5, 144.5, 164.5, 184.5, 204.5]
ex_cf = [0, 9, 19, 36, 46, 51, 55, 60]
CHARTS["ex-pie"] = pie("expie", "Pie diagram of weights", list(zip(ex_cls, ex_f)), "Pie diagram of the weights (N = 60), in percentages.")
CHARTS["ex-bar"] = bar("exbar", "Bar diagram of weights", ex_cls, ex_f, "Bar diagram: one separate bar per class.", 18, 2, "Weight (g)", "Frequency")
CHARTS["ex-hist"] = histogram("exhist", "Histogram, frequency polygon and curve of weights", ex_b, ex_f,
                              "Histogram on the class boundaries, with the frequency polygon (closed at 54.5 and 214.5) and frequency curve.",
                              18, 2, "Weight (g), class boundaries", polygon=True, curve=True)
CHARTS["ex-ogive"] = ogive("exog", "Ogive of weights", list(zip(ex_b, ex_cf)), "Ogive: C.F. against upper boundaries, joined smoothly.",
                           60, 10, "Weight (g), upper class boundaries", ex_b)
CHARTS["ex-cfpoly"] = ogive("excfp", "Cumulative frequency polygon of weights", list(zip(ex_b, ex_cf)),
                            "Cumulative frequency polygon: the same points joined with straight lines.", 60, 10,
                            "Weight (g), upper class boundaries", ex_b, straight=True)

# ---------- Lecture note 3: central tendency ----------
CHARTS["s3-ogive"] = ogive("s3og", "Reading the median and quartiles from an ogive", list(zip([9.5, 14.5, 19.5, 24.5, 29.5, 34.5, 39.5], [0, 3, 7, 13, 18, 25, 30])),
                           "Ogive of the grouped marks (drawn with straight segments). Across from N/4 = 7.5, N/2 = 15 and 3N/4 = 22.5, then down: Q1 ≈ 19.92, Me = 26.5, Q3 ≈ 32.71.",
                           30, 5, "Marks, upper class boundaries", [9.5, 14.5, 19.5, 24.5, 29.5, 34.5, 39.5],
                           readings=[(7.5, 19.92, "Q1"), (15, 26.5, "Me"), (22.5, 32.71, "Q3")], straight=True)
CHARTS["s3-mode"] = histogram("s3mode", "Locating the mode from the histogram", [9.5, 14.5, 19.5, 24.5, 29.5, 34.5, 39.5], [3, 4, 5, 6, 7, 5],
                              "Mode from the histogram: the crossing lines in the modal bar (29.5–34.5) drop onto Mo ≈ 31.17.",
                              8, 1, "Marks, class boundaries", mode_build=4)

# ---------- Lecture note 2: bar diagrams and line graphs ----------
CHARTS["s2-vbar"] = bar("s2vbar", "Vertical bar graph of favourite colours", ["Blue", "Red", "Green", "Purple", "Other"], [6, 9, 2, 3, 6],
                        "Vertical bar graph (column diagram): students' favourite colours, with categories on the X-axis.", 12, 2, "Colour", "Frequency")
CHARTS["s2-hbar"] = hbar("s2hbar", "Horizontal bar graph of favourite colours", ["Green", "Blue", "Yellow", "Red"], [15, 20, 5, 10],
                         "Horizontal bar graph: categories on the Y-axis, values on the X-axis.", 25, 5, "Number of students", "Colour")
bcom = ["A", "B", "C", "D"]
shifts = [(1, "Morning shift", [12, 17, 25, 28]), (3, "Night shift", [28, 8, 12, 20])]
CHARTS["s2-subbar"] = multibar("s2subbar", "Sub-divided bar diagram of B.Com students", bcom, shifts,
                               "Sub-divided (component) bar diagram: each section's bar is split into morning and night shifts; the bar's full height is the section total.",
                               60, 10, "Section", "No. of students", stacked=True)
CHARTS["s2-subhbar"] = hbar("s2subhbar", "Horizontal sub-divided bar diagram", bcom, None,
                            "The same data as a horizontal sub-divided bar diagram.", 50, 10, "No. of students", "Section", stacked_series=shifts)
CHARTS["s2-multibar"] = multibar("s2multibar", "Multiple bar diagram of B.Com students", bcom, shifts,
                                 "Multiple bar diagram: the morning and night bars stand side by side for each section, so the two shifts are easy to compare.",
                                 35, 5, "Section", "No. of students")
CHARTS["s2-multiline"] = line("s2mline", "Exports of companies X, Y and Z", ["1993", "1994", "1995", "1996", "1997", "1998", "1999"],
                              [(1, "Company X", [30, 60, 40, 70, 100, 50, 120]), (6, "Company Y", [80, 40, 60, 60, 80, 97, 140]),
                               (5, "Company Z", [60, 90, 120, 90, 60, 80, 100])],
                              "Multiple line graph: exports (Rs crores) of three companies on the same axes, with a legend to tell the lines apart.",
                              0, 150, 25, "Years", "Amount (Rs crores)", point_labels=False)


def render(src, dst):
    import re
    text = open(src).read()

    def rep(m):
        key = m.group(1)
        return CHARTS[key]
    out = re.sub(r"<!--CHART:([\w-]+)-->", rep, text)
    missing = re.findall(r"<!--CHART:", out)
    assert not missing
    open(dst, "w").write(out)


if __name__ == "__main__":
    import sys
    for pair in sys.argv[1:]:
        s, d = pair.split("=")
        render(s, d)
        print("rendered", d)
