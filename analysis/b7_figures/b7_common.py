"""b7_common.py -- shared drawing helpers for the three explanatory figures
(fig1_concept, fig2_methods, fig3_filter).

All coordinates are in millimetres at the printed size, measured from the TOP-LEFT corner
of the figure (x to the right, y downwards). Each figure is drawn at its final width of
170 mm, so font sizes given here are the printed sizes.

Visual language (house figure style): white page, square corners, flat fills, no shadows,
no gradients, no icons. Colours and their meaning are the same in all three figures:
  NAVY       the evaluation set-up of this paper (shared filter, shared measurements)
  SLATE      proposal methods, settings and other context
  LIGHT      data and outputs (light blue, dark text)
Font: Liberation Serif (metric-compatible with Times New Roman, which is not installed),
embedded as TrueType (pdf.fonttype 42).

A layout checker records every text with the rectangle that must contain it, every card,
and every arrow, and reports texts that leave their container, texts that overlap each
other, and arrows that cut into a card. Each figure script calls check() before saving.
"""
from __future__ import annotations

import os as _os, pathlib as _pl
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle, Polygon  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

MM = 1 / 25.4
FIG_W = 170.0

NAVY = "#1F3864"
SLATE = "#3F4A5A"
LIGHT = "#BDD7EE"
DARK = "#1A1A1A"
ARROW = "#2F4B7C"
BORDER = "#404040"
GREY_FRAME = "#8A9099"

TITLE_PT = 8.5
BODY_PT = 8.0
LINE_MM = 3.45          # baseline-to-baseline distance for 8 pt body lines
BORDER_PT = 0.7

plt.rcParams.update({
    "font.family": "Liberation Serif",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "mathtext.fontset": "custom",
    "mathtext.rm": "Liberation Serif",
    "mathtext.it": "Liberation Serif:italic",
    "mathtext.bf": "Liberation Serif:bold",
    "mathtext.sf": "Liberation Serif",
    "mathtext.tt": "Liberation Serif",
    "mathtext.cal": "Liberation Serif",
    "axes.linewidth": 0,
})


class Canvas:
    def __init__(self, height_mm: float, width_mm: float = FIG_W):
        self.W, self.H = width_mm, height_mm
        self.fig = plt.figure(figsize=(width_mm * MM, height_mm * MM))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, width_mm)
        self.ax.set_ylim(height_mm, 0)          # y downwards
        self.ax.set_axis_off()
        self.texts: list[tuple] = []            # (artist, container rect or None, tag)
        self.cards: list[tuple] = []            # rects (x, y, w, h) arrows must not enter
        self.arrows: list[tuple] = []           # list of (bbox, tag)

    # ---------------------------------------------------------------- primitives
    def rect(self, x, y, w, h, fc="white", ec=BORDER, lw=BORDER_PT, ls="-", z=2,
             solid=True):
        r = Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, linewidth=lw,
                      linestyle=ls, zorder=z, joinstyle="miter")
        self.ax.add_patch(r)
        if solid:
            self.cards.append((x, y, w, h))
        return r

    def text(self, x, y, s, size=BODY_PT, weight="normal", style="normal", color=DARK,
             ha="center", va="center", container=None, tag="", z=5):
        t = self.ax.text(x, y, s, fontsize=size, fontweight=weight, fontstyle=style,
                         color=color, ha=ha, va=va, zorder=z)
        self.texts.append((t, container, tag or s))
        return t

    def lines(self, x, y_top, lines, container, size=BODY_PT, color=DARK, step=LINE_MM,
              ha="center"):
        """Draw a list of lines; each item is a string or (string, style, weight)."""
        for i, item in enumerate(lines):
            if isinstance(item, str):
                s, st, wt = item, "normal", "normal"
            else:
                s, st, wt = (list(item) + ["normal", "normal"])[:3]
            self.text(x, y_top + step * (i + 0.5), s, size=size, style=st, weight=wt,
                      color=color, ha=ha, container=container)

    # ---------------------------------------------------------------- composites
    def card(self, x, y, w, h, title, body=(), kind="slate", head_h=5.2, body_pad=None,
             title_lines=None):
        """Card: coloured header with bold title over a white body of short lines."""
        fc = {"navy": NAVY, "slate": SLATE, "light": LIGHT}[kind]
        tc = DARK if kind == "light" else "white"
        self.rect(x, y, w, h, fc="white")
        self.rect(x, y, w, head_h, fc=fc, solid=False, z=3)
        self.rect(x, y, w, h, fc="none", solid=False, z=4)      # crisp outer border
        titles = title if isinstance(title, (list, tuple)) else [title]
        n = len(titles)
        for i, t in enumerate(titles):
            ty = y + head_h * (i + 0.5) / n + (0.15 if n == 1 else 0)
            self.text(x + w / 2, ty, t, size=TITLE_PT, weight="bold", color=tc,
                      container=(x, y, w, head_h))
        if body:
            nb = len(body)
            body_h = h - head_h
            top = y + head_h + (body_h - nb * LINE_MM) / 2 if body_pad is None else \
                y + head_h + body_pad
            self.lines(x + w / 2, top, body, container=(x, y + head_h, w, body_h))

    def box(self, x, y, w, h, lines, fc="white", color=DARK, step=LINE_MM):
        """Plain box: white (or one navy backbone) with centred lines."""
        self.rect(x, y, w, h, fc=fc)
        n = len(lines)
        top = y + (h - n * step) / 2
        self.lines(x + w / 2, top, lines, container=(x, y, w, h), color=color, step=step)

    def frame(self, x, y, w, h, title=None, grey=False, title_size=TITLE_PT, title_y=2.9,
              title_ha="center"):
        ec = GREY_FRAME if grey else "black"
        self.rect(x, y, w, h, fc="none", ec=ec, lw=0.8, ls=(0, (4, 2.5)), z=1, solid=False)
        if title:
            tx = x + w / 2 if title_ha == "center" else x + 2.0
            self.text(tx, y + title_y, title, size=title_size, weight="bold", ha=title_ha,
                      container=(x, y, w, 2 * title_y))

    def block_arrow(self, x0, y0, x1, y1, width=2.2, head_w=4.6, head_l=2.6, tag="arrow"):
        """Straight thick block arrow from (x0, y0) to the tip (x1, y1)."""
        import math
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        px, py = -uy, ux
        bl = L - head_l
        pts = [
            (x0 + px * width / 2, y0 + py * width / 2),
            (x0 + ux * bl + px * width / 2, y0 + uy * bl + py * width / 2),
            (x0 + ux * bl + px * head_w / 2, y0 + uy * bl + py * head_w / 2),
            (x1, y1),
            (x0 + ux * bl - px * head_w / 2, y0 + uy * bl - py * head_w / 2),
            (x0 + ux * bl - px * width / 2, y0 + uy * bl - py * width / 2),
            (x0 - px * width / 2, y0 - py * width / 2),
        ]
        self.ax.add_patch(Polygon(pts, closed=True, facecolor=ARROW, edgecolor="none",
                                  zorder=6))
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.arrows.append(((min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)), tag))

    def elbow_arrow(self, pts, lw_pt=2.4, head_w=3.6, head_l=2.4, tag="elbow"):
        """Thick orthogonal polyline ending in an arrow head at pts[-1]."""
        import math
        (xa, ya), (xb, yb) = pts[-2], pts[-1]
        L = math.hypot(xb - xa, yb - ya)
        ux, uy = (xb - xa) / L, (yb - ya) / L
        px, py = -uy, ux
        base = (xb - ux * head_l, yb - uy * head_l)
        line_pts = list(pts[:-1]) + [base]
        xs = [p[0] for p in line_pts]
        ys = [p[1] for p in line_pts]
        self.ax.add_line(Line2D(xs, ys, color=ARROW, linewidth=lw_pt, zorder=6,
                                solid_joinstyle="miter", solid_capstyle="butt"))
        head = [(base[0] + px * head_w / 2, base[1] + py * head_w / 2), (xb, yb),
                (base[0] - px * head_w / 2, base[1] - py * head_w / 2)]
        self.ax.add_patch(Polygon(head, closed=True, facecolor=ARROW, edgecolor="none",
                                  zorder=6))
        # record each straight segment for the crossing check
        segs = list(zip(line_pts[:-1], line_pts[1:]))
        for (a, b) in segs:
            self.arrows.append(((min(a[0], b[0]) - 0.4, min(a[1], b[1]) - 0.4,
                                 abs(a[0] - b[0]) + 0.8, abs(a[1] - b[1]) + 0.8), tag))
        hx = [p[0] for p in head]; hy = [p[1] for p in head]
        self.arrows.append(((min(hx), min(hy), max(hx) - min(hx), max(hy) - min(hy)), tag))

    def connector(self, pts, lw_pt=0.6, color=BORDER, ls="-"):
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        self.ax.add_line(Line2D(xs, ys, color=color, linewidth=lw_pt, linestyle=ls,
                                zorder=1))

    # ---------------------------------------------------------------- checks
    def check(self, verbose=True) -> list[str]:
        r = self.fig.canvas.get_renderer()
        inv = self.ax.transData.inverted()
        boxes = []
        problems = []
        min_size = min(t.get_fontsize() for t, _, _ in self.texts)
        for t, cont, tag in self.texts:
            bb = t.get_window_extent(renderer=r)
            (x0, y1), (x1, y0) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
            box = (x0, y0, x1, y1)        # y0 < y1 in mm-down coordinates
            boxes.append((box, tag))
            if x0 < 0.3 or x1 > self.W - 0.3 or y0 < 0.2 or y1 > self.H - 0.2:
                problems.append(f"outside page: {tag!r} {box}")
            if cont is not None:
                cx, cy, cw, ch = cont
                if x0 < cx + 0.6 or x1 > cx + cw - 0.6 or y0 < cy + 0.15 or y1 > cy + ch - 0.15:
                    problems.append(f"leaves container: {tag!r} text={tuple(round(v, 1) for v in box)}"
                                    f" container={tuple(round(v, 1) for v in cont)}")
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, ta = boxes[i]; b, tb = boxes[j]
                if a[0] < b[2] - 0.05 and b[0] < a[2] - 0.05 and a[1] < b[3] - 0.05 and b[1] < a[3] - 0.05:
                    problems.append(f"text overlap: {ta!r} / {tb!r}")
        for (ax_, ay, aw, ah), tag in self.arrows:
            for (cx, cy, cw, ch) in self.cards:
                s = 0.35
                if ax_ < cx + cw - s and cx + s < ax_ + aw and ay < cy + ch - s and cy + s < ay + ah:
                    problems.append(f"arrow {tag!r} enters card at {(round(cx,1), round(cy,1))}")
            for box, ttag in boxes:
                if ax_ < box[2] and box[0] < ax_ + aw and ay < box[3] and box[1] < ay + ah:
                    problems.append(f"arrow {tag!r} touches text {ttag!r}")
        if verbose:
            print(f"smallest font: {min_size} pt; texts: {len(self.texts)}; problems: {len(problems)}")
            for p in problems:
                print("  ", p)
        return problems

    def save(self, path_pdf: str, png_dir: str | None = None, dpi=200):
        self.fig.savefig(path_pdf, format="pdf")
        if png_dir:
            import subprocess
            stem = _pl.Path(path_pdf).stem
            subprocess.run(["pdftoppm", "-png", "-r", str(dpi), "-singlefile", path_pdf,
                            str(_pl.Path(png_dir) / stem)], check=True)


FIG_DIR = _os.environ.get("B7_FIG_DIR", str(_pl.Path(_CCID_ROOT).parent / "rev3" / "figs"))
