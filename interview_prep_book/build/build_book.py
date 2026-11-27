#!/usr/bin/env python3
"""
Builds the Fresher CSE Interview Preparation Book (PDF) from the Markdown-style
source files in ../content/.

Supported source syntax (see ../README.md):
  # Chapter N: Title        -> chapter heading (new page, TOC level 0)
  ## Title                  -> section heading (TOC level 1)
  ### Title                 -> sub-section heading
  plain paragraphs, blank-line separated
  - bullet / 1. numbered
  > **Real-World Example:** text   (callouts; labels: Real-World Example,
                                    Common Mistake, Interview Tip, Key Point,
                                    Key Takeaways)
  ```java ... ```          -> code block (lang label shown)
  ```diagram Caption ...``` -> vector diagram (see make_diagram)
  Q: question / A: answer  -> auto-numbered interview question (Q1, Q2, ...)
  TQ: question             -> auto-numbered tricky output question (T1, T2, ...)
  Output: lines            -> output box (under a TQ code block)
  Why: text                -> explanation under a TQ
  | a | b |  pipe tables (first row = header)
  @pagebreak
"""
import os
import re
import sys
import glob

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
    Preformatted, PageBreak, CondPageBreak, KeepTogether,
    NextPageTemplate, Flowable,
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily, stringWidth
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon
from reportlab.platypus.tableofcontents import TableOfContents

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CONTENT_DIR = os.path.join(ROOT, "content")
OUT_PDF = os.path.join(ROOT, "Fresher_CSE_Interview_Prep_Book.pdf")

# ---------------------------------------------------------------- fonts
FD = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("Sans", FD + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", FD + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Mono", FD + "DejaVuSansMono.ttf"))
pdfmetrics.registerFont(TTFont("Mono-Bold", FD + "DejaVuSansMono-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif", FD + "DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", FD + "DejaVuSerif-Bold.ttf"))
registerFontFamily("Sans", normal="Sans", bold="Sans-Bold", italic="Sans", boldItalic="Sans-Bold")
registerFontFamily("Mono", normal="Mono", bold="Mono-Bold", italic="Mono", boldItalic="Mono-Bold")
registerFontFamily("Serif", normal="Serif", bold="Serif-Bold", italic="Serif", boldItalic="Serif-Bold")

# ---------------------------------------------------------------- palette
NAVY = colors.HexColor("#1F3A5F")
TEAL = colors.HexColor("#0F766E")
INK = colors.HexColor("#1F2937")
MUTED = colors.HexColor("#6B7280")
CODE_BG = colors.HexColor("#F3F5F8")
CODE_EDGE = colors.HexColor("#D9DEE7")
OUTPUT_BG = colors.HexColor("#FFF9E6")
OUTPUT_EDGE = colors.HexColor("#E8C766")
GRID = colors.HexColor("#D1D5DB")

CALLOUTS = {
    "real-world example": ("Real-World Example", colors.HexColor("#EAF2FB"), colors.HexColor("#2563EB")),
    "common mistake": ("Common Mistake", colors.HexColor("#FDECEC"), colors.HexColor("#DC2626")),
    "interview tip": ("Interview Tip", colors.HexColor("#E8F7EF"), colors.HexColor("#16A34A")),
    "key point": ("Key Point", colors.HexColor("#FFF6DB"), colors.HexColor("#D97706")),
    "key takeaways": ("Key Takeaways", colors.HexColor("#F1EEFF"), colors.HexColor("#7C3AED")),
}

PAGE_W, PAGE_H = A4
MARGIN_L = MARGIN_R = 2.0 * cm
MARGIN_T = 2.3 * cm
MARGIN_B = 2.0 * cm
FRAME_W = PAGE_W - MARGIN_L - MARGIN_R
CODE_MAX_CHARS = 92

# ---------------------------------------------------------------- styles
def _ps(name, **kw):
    base = dict(fontName="Serif", fontSize=9.6, leading=14.2, textColor=INK,
                spaceAfter=5, spaceBefore=0, alignment=TA_LEFT)
    base.update(kw)
    return ParagraphStyle(name, **base)

S = {
    "body": _ps("body"),
    "chap_label": _ps("chap_label", fontName="Sans-Bold", fontSize=9, leading=12,
                      textColor=TEAL, spaceAfter=2),
    "h1": _ps("h1", fontName="Sans-Bold", fontSize=22, leading=27, textColor=NAVY,
              spaceAfter=10),
    "h2": _ps("h2", fontName="Sans-Bold", fontSize=13.5, leading=18, textColor=NAVY,
              spaceBefore=12, spaceAfter=5),
    "h3": _ps("h3", fontName="Sans-Bold", fontSize=10.8, leading=14, textColor=TEAL,
              spaceBefore=8, spaceAfter=3),
    "bullet": _ps("bullet", leftIndent=14, bulletIndent=3, spaceAfter=3,
                  bulletFontName="Sans-Bold", bulletFontSize=9.4),
    "q": _ps("q", fontName="Sans-Bold", fontSize=9.6, leading=13.6, textColor=NAVY,
             spaceBefore=7, spaceAfter=2),
    "a": _ps("a", leftIndent=14, spaceAfter=6),
    "caption": _ps("caption", fontName="Sans", fontSize=8, leading=10.5,
                   textColor=MUTED, alignment=TA_CENTER, spaceBefore=3, spaceAfter=8),
    "codelabel": _ps("codelabel", fontName="Sans-Bold", fontSize=7.4, leading=9,
                     textColor=MUTED, spaceBefore=4, spaceAfter=1),
    "code": ParagraphStyle("code", fontName="Mono", fontSize=7.8, leading=10.3,
                           textColor=INK),
    "cell": _ps("cell", fontSize=8.4, leading=11, spaceAfter=0),
    "cellh": _ps("cellh", fontName="Sans-Bold", fontSize=8.4, leading=11,
                 textColor=colors.white, spaceAfter=0),
    "callout_t": _ps("callout_t", fontName="Sans-Bold", fontSize=8.6, leading=11.5,
                     spaceAfter=2),
    "callout_b": _ps("callout_b", fontSize=9.1, leading=13.2, spaceAfter=2),
    "toc0": ParagraphStyle("toc0", fontName="Sans-Bold", fontSize=10.5, leading=17,
                           leftIndent=0, spaceBefore=6, textColor=NAVY),
    "toc1": ParagraphStyle("toc1", fontName="Serif", fontSize=9.2, leading=13.5,
                           leftIndent=16, textColor=INK),
    "front_title": ParagraphStyle("front_title", fontName="Sans-Bold", fontSize=26,
                                  leading=32, textColor=colors.white),
}


def _bullet_style():
    return S["bullet"]


# ---------------------------------------------------------------- inline markup
def inline(text):
    t = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"`([^`]+)`",
               lambda m: '<font name="Mono" size="8.4" color="#7C2D12">%s</font>' % m.group(1),
               t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return t


# ---------------------------------------------------------------- code blocks
def _wrap_code_line(ln, limit=CODE_MAX_CHARS):
    """Split an over-long code line at a space; continuation lines are indented."""
    out = []
    indent = len(ln) - len(ln.lstrip())
    cont = " " * (indent + 4)
    while len(ln) > limit:
        cut = ln.rfind(" ", 0, limit)
        if cut <= indent:
            cut = limit
        out.append(ln[:cut].rstrip())
        ln = cont + ln[cut:].lstrip()
    out.append(ln)
    return out


def code_block(lines, label=None, bg=CODE_BG, edge=CODE_EDGE, width=FRAME_W):
    rows = []
    expanded = []
    for ln in lines:
        expanded.extend(_wrap_code_line(ln) if len(ln) > CODE_MAX_CHARS else [ln])
    for ln in expanded:
        rows.append([Preformatted(ln if ln.strip() else " ", S["code"])])
    if not rows:
        rows = [[Preformatted(" ", S["code"])]]
    tbl = Table(rows, colWidths=[width - 24], splitByRow=1)
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 0.6, edge),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 0.6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0.6),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 7),
    ]))
    out = []
    if label:
        out.append(Paragraph(label, S["codelabel"]))
    out.append(tbl)
    out.append(Spacer(1, 7))
    return out


# ---------------------------------------------------------------- callouts
def callout(label, body_lines):
    key = label.strip().lower()
    title, bg, bar = CALLOUTS.get(key, (label, colors.HexColor("#F3F4F6"), NAVY))
    flow = [Paragraph(title, S["callout_t"])]
    bullets = []
    for ln in body_lines:
        if ln.startswith("- "):
            bullets.append(ln[2:])
        else:
            if bullets:
                flow.extend(Paragraph(b, S["callout_b"], bulletText="\u2022") for b in bullets)
                bullets = []
            flow.append(Paragraph(inline(ln), S["callout_b"]))
    if bullets:
        flow.extend(Paragraph(inline(b), S["callout_b"], bulletText="\u2022") for b in bullets)
    tbl = Table([[flow]], colWidths=[FRAME_W])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.2, bar),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    return [tbl, Spacer(1, 9)]


# ---------------------------------------------------------------- tables
def md_table(rows):
    header = rows[0]
    body = rows[1:]
    ncol = len(header)
    data = [[Paragraph(inline(c), S["cellh"]) for c in header]]
    for r in body:
        r = r + [""] * (ncol - len(r))
        data.append([Paragraph(inline(c), S["cell"]) for c in r[:ncol]])
    # proportional column widths from text length
    lens = []
    for i in range(ncol):
        cells = [re.sub(r"[*`]", "", (rw[i] if i < len(rw) else "")) for rw in [header] + body]
        longest_word = max(len(w) for c in cells for w in (c.split() or [""]))
        lens.append(max(12, max(len(c) for c in cells), longest_word * 1.35))
    total = float(sum(min(l, 60) for l in lens))
    widths = [FRAME_W * min(l, 60) / total for l in lens]
    tbl = Table(data, colWidths=widths, repeatRows=1, splitByRow=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("GRID", (0, 0), (-1, -1), 0.4, GRID),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            style.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F7F9FC")))
    tbl.setStyle(TableStyle(style))
    return [tbl, Spacer(1, 9)]


# ---------------------------------------------------------------- diagrams
DIAG_FS = 7.7
DIAG_LH = 9.6
DIAG_FILL = colors.HexColor("#E8EEF7")
DIAG_HI = colors.HexColor("#CCFBF1")


def _wrap(text, max_w, fs=DIAG_FS, font="Sans"):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        cand = (cur + " " + w).strip()
        if stringWidth(cand, font, fs) <= max_w or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def make_diagram(spec_lines, caption, width=FRAME_W - 10):
    """Mini layout language:
         A | B | C          side-by-side boxes
         A -> B -> C        horizontal chain with arrows
         v                  vertical arrow from the row above to the row below
         label beginning with '*' is highlighted
    """
    elems = []
    for raw in spec_lines:
        line = raw.strip()
        if not line:
            continue
        if line == "v":
            elems.append(("down",))
        elif "->" in line:
            elems.append(("row", "chain", [x.strip() for x in line.split("->")]))
        elif "|" in line:
            elems.append(("row", "row", [x.strip() for x in line.split("|")]))
        else:
            elems.append(("row", "row", [line]))

    laid = []
    for e in elems:
        if e[0] == "down":
            laid.append({"kind": "down", "h": 24})
            continue
        mode, items = e[1], e[2]
        n = len(items)
        gap = 16 if mode == "chain" else 10
        bw = (width - gap * (n - 1)) / float(n)
        wrapped = [_wrap(t.lstrip("*"), bw - 10) for t in items]
        bh = max(max(len(w) for w in wrapped) * DIAG_LH + 11, 30)
        laid.append({"kind": "row", "mode": mode, "items": items, "wrapped": wrapped,
                     "bw": bw, "bh": bh, "gap": gap})

    # positions (top-down)
    y = 0.0
    prev_row = None
    pending_down = False
    for item in laid:
        if item["kind"] == "down":
            item["top"] = y
            y += item["h"]
            pending_down = True
            continue
        if prev_row is not None and not pending_down:
            y += 8  # gap between rows without arrow
        item["top"] = y
        y += item["bh"]
        prev_row = item
        pending_down = False
    total_h = y + 2

    d = Drawing(width, total_h)
    cx = width / 2.0
    box_rows = [it for it in laid if it["kind"] == "row"]
    for idx, it in enumerate(laid):
        if it["kind"] == "down":
            above = None
            below = None
            for j in range(idx - 1, -1, -1):
                if laid[j]["kind"] == "row":
                    above = laid[j]
                    break
            for j in range(idx + 1, len(laid)):
                if laid[j]["kind"] == "row":
                    below = laid[j]
                    break
            if above and below:
                y1 = total_h - (above["top"] + above["bh"])
                y2 = total_h - below["top"]
                d.add(Line(cx, y1, cx, y2 + 6, strokeColor=NAVY, strokeWidth=1.1))
                d.add(Polygon([cx - 4, y2 + 7, cx + 4, y2 + 7, cx, y2], fillColor=NAVY,
                              strokeColor=NAVY, strokeWidth=0.3))
            continue
        bw, bh = it["bw"], it["bh"]
        yb = total_h - (it["top"] + bh)
        for i, (lbl, wl) in enumerate(zip(it["items"], it["wrapped"])):
            x = i * (bw + it["gap"])
            hi = lbl.startswith("*")
            d.add(Rect(x, yb, bw, bh, rx=4, ry=4,
                       fillColor=DIAG_HI if hi else DIAG_FILL,
                       strokeColor=TEAL if hi else NAVY, strokeWidth=0.9))
            mid = yb + bh / 2.0
            top_line = mid + (len(wl) - 1) * DIAG_LH / 2.0
            for k, txt in enumerate(wl):
                d.add(String(x + bw / 2.0, top_line - k * DIAG_LH - DIAG_FS * 0.35, txt,
                             textAnchor="middle", fontName="Sans", fontSize=DIAG_FS,
                             fillColor=INK))
            if it["mode"] == "chain" and i < len(it["items"]) - 1:
                x1 = x + bw
                x2 = x + bw + it["gap"]
                d.add(Line(x1, mid, x2 - 5, mid, strokeColor=NAVY, strokeWidth=1.1))
                d.add(Polygon([x2 - 6, mid + 3.6, x2 - 6, mid - 3.6, x2, mid], fillColor=NAVY,
                              strokeColor=NAVY, strokeWidth=0.3))
    d.hAlign = "CENTER"
    cap = Paragraph(inline(caption), S["caption"])
    return [KeepTogether([d, cap])]


# ---------------------------------------------------------------- heading flowable
def heading_para(text, style_name, level):
    p = Paragraph(inline(text), S[style_name])
    p._toc_level = level
    p._toc_text = re.sub(r"[*`]", "", text)
    return p


# ---------------------------------------------------------------- parser
def read_sources():
    files = sorted(glob.glob(os.path.join(CONTENT_DIR, "*.md")))
    texts = []
    for f in files:
        with open(f, encoding="utf-8") as fh:
            texts.append((os.path.basename(f), fh.read()))
    return texts


def parse(md):
    lines = md.split("\n")
    i = 0
    out = []
    n = len(lines)
    while i < n:
        raw = lines[i]
        s = raw.rstrip()
        st = s.strip()
        if not st:
            i += 1
            continue
        if st.startswith("```"):
            lang = st[3:].strip()
            body = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                body.append(lines[i].rstrip("\n"))
                i += 1
            i += 1  # closing fence
            if lang.startswith("diagram"):
                out.append(("diagram", lang[len("diagram"):].strip(), body))
            else:
                out.append(("code", lang, body))
            continue
        if st == "@pagebreak":
            out.append(("pagebreak",))
            i += 1
            continue
        if st.startswith("# "):
            out.append(("h1", st[2:].strip()))
            i += 1
            continue
        if st.startswith("## "):
            out.append(("h2", st[3:].strip()))
            i += 1
            continue
        if st.startswith("### "):
            out.append(("h3", st[4:].strip()))
            i += 1
            continue
        if st.startswith(">"):
            body = []
            label = None
            while i < n and lines[i].strip().startswith(">"):
                t = lines[i].strip()[1:].strip()
                m = re.match(r"^\*\*(.+?):\*\*\s*(.*)$", t)
                if m and label is None:
                    label = m.group(1)
                    if m.group(2):
                        body.append(m.group(2))
                else:
                    body.append(t)
                i += 1
            out.append(("callout", label or "Key Point", body))
            continue
        if st.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip().strip("|"))
                rows[-1] = [c.strip() for c in rows[-1].split("|")]
                i += 1
            # rows are lists now; separator row detection
            rows = [r for r in rows if not all(re.match(r"^:?-{2,}:?$", c) for c in r if c)]
            out.append(("table", rows))
            continue
        m = re.match(r"^(TQ|Q):\s*(.*)$", st)
        if m:
            out.append((m.group(1), m.group(2)))
            i += 1
            continue
        if st.startswith("A:"):
            body = [st[2:].strip()]
            i += 1
            while i < n and lines[i].strip() and not re.match(r"^(TQ|Q):|^A:|^#|^```|^\|", lines[i].strip()):
                body.append(lines[i].strip())
                i += 1
            out.append(("a", body))
            continue
        if st.startswith("Output:"):
            body = [st[len("Output:"):].strip()] if st[len("Output:"):].strip() else []
            i += 1
            while i < n and lines[i].strip() and not lines[i].strip().startswith("Why:"):
                body.append(lines[i].rstrip())
                i += 1
            out.append(("output", body))
            continue
        if st.startswith("Why:"):
            body = [st[len("Why:"):].strip()]
            i += 1
            while i < n and lines[i].strip() and not re.match(r"^(TQ|Q):|^#|^```", lines[i].strip()):
                body.append(lines[i].strip())
                i += 1
            out.append(("why", body))
            continue
        if re.match(r"^- ", st):
            while i < n and re.match(r"^- ", lines[i].strip()):
                out.append(("bullet", lines[i].strip()[2:]))
                i += 1
            continue
        if re.match(r"^\d+\. ", st):
            while i < n and re.match(r"^\d+\. ", lines[i].strip()):
                m2 = re.match(r"^(\d+)\. (.*)$", lines[i].strip())
                out.append(("numbered", m2.group(1), m2.group(2)))
                i += 1
            continue
        # plain paragraph
        body = []
        while i < n and lines[i].strip() and not re.match(
                r"^(#|```|>|\||@pagebreak|Q:|TQ:|A:|Output:|Why:|- |\d+\. )", lines[i].strip()):
            body.append(lines[i].strip())
            i += 1
        if not body:
            body = [st]
            i += 1
        out.append(("p", " ".join(body)))
    return out


# ---------------------------------------------------------------- render
class Counters:
    def __init__(self):
        self.q = 0
        self.tq = 0
        self.fig = 0
        self.chapter = ""
        self.started = False


def render(blocks, counters):
    flow = []
    for b in blocks:
        kind = b[0]
        if kind == "h1":
            text = b[1]
            m = re.match(r"^Chapter\s+(\d+):\s*(.*)$", text)
            if counters.started:
                flow.append(PageBreak())
            counters.started = True
            if m:
                counters.chapter = m.group(2)
                flow.append(Paragraph("CHAPTER %s" % m.group(1), S["chap_label"]))
                h = heading_para(m.group(2), "h1", 0)
                h._toc_text = "Chapter %s: %s" % (m.group(1), m.group(2))
                flow.append(h)
            else:
                counters.chapter = text
                flow.append(heading_para(text, "h1", 0))
            flow.append(Spacer(1, 4))
        elif kind == "h2":
            flow.append(CondPageBreak(4.2 * cm))
            flow.append(heading_para(b[1], "h2", 1))
        elif kind == "h3":
            flow.append(CondPageBreak(3.0 * cm))
            flow.append(heading_para(b[1], "h3", 2))
        elif kind == "p":
            flow.append(Paragraph(inline(b[1]), S["body"]))
        elif kind == "bullet":
            flow.append(Paragraph(inline(b[1]), S["bullet"], bulletText="\u2022"))
        elif kind == "numbered":
            flow.append(Paragraph(inline(b[2]), S["bullet"], bulletText=b[1] + "."))
        elif kind == "code":
            cb = code_block(b[2], label=(b[1] or "code").upper() if b[1] else None)
            # short blocks are kept on one page; long blocks may split between rows
            flow.extend(cb if len(b[2]) > 14 else [KeepTogether(cb)])
        elif kind == "diagram":
            counters.fig += 1
            flow.extend(make_diagram(b[2], "Figure %d: %s" % (counters.fig, b[1])))
            flow.append(Spacer(1, 6))
        elif kind == "callout":
            flow.extend(callout(b[1], b[2]))
        elif kind == "table":
            flow.extend(md_table(b[1]))
        elif kind == "pagebreak":
            flow.append(PageBreak())
        elif kind == "Q":
            counters.q += 1
            flow.append(Paragraph("Q%d. %s" % (counters.q, inline(b[1])), S["q"]))
        elif kind == "TQ":
            counters.tq += 1
            flow.append(Paragraph("T%d. %s" % (counters.tq, inline(b[1])), S["q"]))
        elif kind == "a":
            body = b[1]
            flow.append(Paragraph("<font name='Sans-Bold' color='#0F766E'>Answer:</font> " + inline(body[0]),
                                  S["a"]))
            for extra in body[1:]:
                if extra.startswith("- "):
                    flow.append(Paragraph(inline(extra[2:]), S["bullet"], bulletText="\u2022"))
                else:
                    flow.append(Paragraph(inline(extra), S["a"]))
        elif kind == "output":
            flow.append(KeepTogether(code_block(b[1], label="OUTPUT", bg=OUTPUT_BG, edge=OUTPUT_EDGE)))
        elif kind == "why":
            flow.append(Paragraph("<font name='Sans-Bold' color='#0F766E'>Why:</font> " + inline(b[1][0]),
                                  S["a"]))
            for extra in b[1][1:]:
                flow.append(Paragraph(inline(extra), S["a"]))
        else:
            raise ValueError("unknown block %r" % (kind,))
    return flow


def fix_counter_blocks(blocks):
    """Map generic 'Q'/'TQ' tuples through untouched (render handles them)."""
    return blocks


# ---------------------------------------------------------------- document
class BookDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        super().__init__(filename, **kw)
        self.page_chapter = {}
        self.cur_chapter = ""
        self._seq = 0

    def beforeDocument(self):
        self._seq = 0
        self.cur_chapter = ""

    def afterFlowable(self, flowable):
        if hasattr(flowable, "_toc_level"):
            level = flowable._toc_level
            text = flowable._toc_text
            self._seq += 1
            key = "h%d" % self._seq
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(text, key, level=level, closed=(level > 0))
            self.notify("TOCEntry", (level, text, self.page, key))
            if level == 0:
                self.cur_chapter = text
        self.page_chapter[self.page] = self.cur_chapter


def draw_cover(canv, doc):
    canv.saveState()
    canv.setFillColor(NAVY)
    canv.rect(0, PAGE_H * 0.38, PAGE_W, PAGE_H * 0.62, stroke=0, fill=1)
    canv.setFillColor(TEAL)
    canv.rect(0, PAGE_H * 0.38 - 10, PAGE_W, 10, stroke=0, fill=1)
    canv.setFillColor(colors.white)
    canv.setFont("Sans-Bold", 10)
    canv.drawString(2.2 * cm, PAGE_H - 2.6 * cm, "CAREER READINESS SERIES  |  EDITION 2026")
    canv.setFont("Sans-Bold", 34)
    canv.drawString(2.2 * cm, PAGE_H * 0.72, "Fresher CSE")
    canv.drawString(2.2 * cm, PAGE_H * 0.72 - 42, "Interview Preparation")
    canv.setFont("Sans-Bold", 34)
    canv.drawString(2.2 * cm, PAGE_H * 0.72 - 84, "Book")
    canv.setFont("Sans", 11.5)
    canv.setFillColor(colors.HexColor("#CFE3F7"))
    sub = "Core Java  \u2022  OOP  \u2022  Collections  \u2022  Exception Handling  \u2022  Multithreading"
    canv.drawString(2.2 * cm, PAGE_H * 0.72 - 124, sub)
    sub2 = "SQL  \u2022  React.js  \u2022  REST APIs  \u2022  ASP.NET Core"
    canv.drawString(2.2 * cm, PAGE_H * 0.72 - 141, sub2)
    canv.setFillColor(colors.white)
    canv.setFont("Sans-Bold", 12)
    canv.drawString(2.2 * cm, PAGE_H * 0.38 - 70,
                    "200 Interview Questions  \u2022  50 Tricky Output Questions  \u2022  30 Coding Problems")
    canv.setFillColor(INK)
    canv.setFont("Serif", 10)
    canv.drawString(2.2 * cm, 4.6 * cm,
                    "Written for B.Tech Computer Science fresh graduates preparing for")
    canv.drawString(2.2 * cm, 4.6 * cm - 14, "campus, off-campus and product-company technical rounds.")
    canv.setFont("Sans", 8.5)
    canv.setFillColor(MUTED)
    canv.drawString(2.2 * cm, 2.2 * cm,
                    "Technical content verified against language/framework behaviour; see Appendix A.")
    canv.restoreState()


def make_header_footer(doc, title):
    def _draw(canv, d):
        canv.saveState()
        canv.setStrokeColor(GRID)
        canv.setLineWidth(0.5)
        canv.line(MARGIN_L, PAGE_H - 1.45 * cm, PAGE_W - MARGIN_R, PAGE_H - 1.45 * cm)
        canv.setFont("Sans", 7.8)
        canv.setFillColor(MUTED)
        canv.drawString(MARGIN_L, PAGE_H - 1.15 * cm, "Fresher CSE Interview Preparation Book")
        chap = d.page_chapter.get(d.page, "")
        if chap:
            canv.drawRightString(PAGE_W - MARGIN_R, PAGE_H - 1.15 * cm, chap[:80])
        canv.drawCentredString(PAGE_W / 2.0, 1.1 * cm, str(d.page))
        canv.restoreState()
    return _draw


def build(out_pdf=OUT_PDF):
    sources = read_sources()
    all_blocks = {}
    for name, text in sources:
        all_blocks[name] = parse(text)

    order = [n for n, _ in sources]
    front_names = [n for n in order if n.startswith("00_")]
    chapter_names = [n for n in order if not n.startswith("00_")]

    def make_story(counters):
        story = []
        story.append(NextPageTemplate("body"))
        story.append(PageBreak())
        # Table of contents
        toc = TableOfContents()
        toc.levelStyles = [S["toc0"], S["toc1"]]
        story.append(Paragraph("Table of Contents", S["h1"]))
        story.append(Spacer(1, 6))
        story.append(toc)
        story.append(PageBreak())
        counters.started = False
        for name in front_names + chapter_names:
            story.extend(render(all_blocks[name], counters))
        return story

    def build_once(pages_chapter=None):
        doc = BookDoc(out_pdf, pagesize=A4, leftMargin=MARGIN_L, rightMargin=MARGIN_R,
                      topMargin=MARGIN_T, bottomMargin=MARGIN_B,
                      title="Fresher CSE Interview Preparation Book",
                      author="Interview Prep Series", subject="Technical interview preparation for B.Tech CSE freshers")
        frame_cover = Frame(0, 0, PAGE_W, PAGE_H, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        frame_body = Frame(MARGIN_L, MARGIN_B, FRAME_W, PAGE_H - MARGIN_T - MARGIN_B, id="body")
        hf = make_header_footer(doc, "")
        doc.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=hf),
        ])
        if pages_chapter:
            doc.page_chapter = dict(pages_chapter)
        counters = Counters()
        story = [Spacer(1, 1)]  # cover page content (drawn by onPage)
        story += make_story(counters)
        return doc, story

    # Several passes: the first resolves the TOC page numbers, the next ones
    # refresh the page->chapter mapping used by the running header.
    prev = {}
    for _ in range(3):
        doc, story = build_once(prev)
        doc.multiBuild(story)
        prev = doc.page_chapter
    print("Wrote %s (%d pages)" % (out_pdf, doc.page))
    return out_pdf


if __name__ == "__main__":
    build()
