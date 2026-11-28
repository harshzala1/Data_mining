#!/usr/bin/env python3
"""Builds the Software Developer Interview Study Guide PDF from content/*.md.

Kept in tools/ (not build/) because snapshots exclude directories named build.

Markdown subset:
  # Part N: Title            -> full-width part banner (new page)
  ## Title                   -> chapter opener (new page, auto-numbered globally)
  ### Title / #### Title     -> section headings
  paragraphs, **bold**, `inline code`
  - item / 1. item / - [ ] checklist (indent continuation lines by 2 spaces)
  | a | b |  pipe tables
  ```java ... ```         code box;  ```output ... ```  output box
  Q: question  /  A: answer  (answers may continue on following lines)
  :::say | :::trap | :::verify | :::tip | :::key | :::study | :::interviewer | :::warning [title] ... :::
  :::flow Caption ... :::  each line "A -> B -> C" is one row of boxes
"""
import os
import re
import glob
import textwrap

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                PageBreak, Table, TableStyle, Preformatted, KeepTogether,
                                CondPageBreak, NextPageTemplate)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CONTENT = os.path.join(ROOT, "content")
OUT_PDF = os.path.join(ROOT, "Software_Developer_Interview_Study_Guide.pdf")

# ---------------------------------------------------------------- fonts
FD = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("Sans", FD + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", FD + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif", FD + "DejaVuSerif.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", FD + "DejaVuSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Mono", FD + "DejaVuSansMono.ttf"))
pdfmetrics.registerFont(TTFont("Mono-Bold", FD + "DejaVuSansMono-Bold.ttf"))
for fam, reg, bold in (("Sans", "Sans", "Sans-Bold"), ("Mono", "Mono", "Mono-Bold")):
    addMapping(fam, 0, 0, reg)
    addMapping(fam, 1, 0, bold)
    addMapping(fam, 0, 1, reg)
    addMapping(fam, 1, 1, bold)

# ---------------------------------------------------------------- palette
NAVY = colors.HexColor("#0F2A44")
NAVY_2 = colors.HexColor("#17406B")
TEAL = colors.HexColor("#0F766E")
TEAL_LIGHT = colors.HexColor("#E6F6F4")
TEAL_SOFT = colors.HexColor("#5EEAD4")
INK = colors.HexColor("#1F2937")
MUTED = colors.HexColor("#6B7280")
RULE = colors.HexColor("#D9E2EC")
ZEBRA = colors.HexColor("#F6F8FB")
CODE_BG = colors.HexColor("#0F172A")
CODE_FG = colors.HexColor("#E2E8F0")
OUT_BG = colors.HexColor("#F0FDF4")
OUT_FG = colors.HexColor("#14532D")
OUT_EDGE = colors.HexColor("#16A34A")

PAGE_W, PAGE_H = A4
MARGIN_L = MARGIN_R = 2.0 * cm
MARGIN_T = 2.3 * cm
MARGIN_B = 2.0 * cm
FRAME_W = PAGE_W - MARGIN_L - MARGIN_R


# ---------------------------------------------------------------- styles
def ps(name, **kw):
    base = dict(fontName="Sans", fontSize=9.6, leading=14.2, textColor=INK, spaceAfter=5)
    base.update(kw)
    return ParagraphStyle(name, **base)


S = {
    "body": ps("body"),
    "small": ps("small", fontSize=8.4, leading=11.6, textColor=MUTED, spaceAfter=3),
    "h2_label": ps("h2_label", fontName="Sans-Bold", fontSize=8.5, leading=11,
                   textColor=TEAL, spaceAfter=4),
    "h2": ps("h2", fontName="Serif-Bold", fontSize=23, leading=28, textColor=NAVY, spaceAfter=2),
    "h2_sub": ps("h2_sub", fontSize=10, leading=14, textColor=MUTED, spaceAfter=0),
    "h3": ps("h3", fontName="Sans-Bold", fontSize=12.6, leading=17, textColor=NAVY,
             spaceBefore=12, spaceAfter=5, keepWithNext=1),
    "h4": ps("h4", fontName="Sans-Bold", fontSize=10.2, leading=14, textColor=TEAL,
             spaceBefore=8, spaceAfter=3, keepWithNext=1),
    "part_label": ps("part_label", fontName="Sans-Bold", fontSize=10, leading=13, textColor=TEAL_SOFT,
                     spaceAfter=6),
    "part_title": ps("part_title", fontName="Serif-Bold", fontSize=28, leading=34,
                     textColor=colors.white, spaceAfter=0),
    "li": ps("li", spaceAfter=3, leftIndent=13, bulletIndent=1, bulletFontName="Sans-Bold",
             bulletFontSize=9.6),
    "cell": ps("cell", fontSize=8.6, leading=11.6, spaceAfter=0),
    "cell_h": ps("cell_h", fontName="Sans-Bold", fontSize=8.6, leading=11.6, textColor=colors.white,
                 spaceAfter=0),
    "code_lbl": ps("code_lbl", fontName="Sans-Bold", fontSize=7.4, leading=9, textColor=TEAL_SOFT,
                   spaceAfter=0),
    "code": ps("code", fontName="Mono", fontSize=7.9, leading=10.9, textColor=CODE_FG, spaceAfter=0),
    "out": ps("out", fontName="Mono", fontSize=7.9, leading=10.9, textColor=OUT_FG, spaceAfter=0),
    "q": ps("q", fontName="Sans-Bold", fontSize=9.6, leading=14, textColor=NAVY, spaceBefore=6,
            spaceAfter=2, keepWithNext=1),
    "a": ps("a", leftIndent=14, spaceAfter=4),
    "toc_part": ps("toc_part", fontName="Sans-Bold", fontSize=10.5, leading=14, textColor=NAVY,
                   spaceBefore=9, spaceAfter=2),
    "toc_ch": ps("toc_ch", fontSize=9.6, leading=13.5, leftIndent=12, spaceAfter=1),
    "toc_page": ps("toc_page", fontName="Sans-Bold", fontSize=9, leading=12, textColor=TEAL,
                   alignment=TA_RIGHT),
    "flow_box": ps("flow_box", fontName="Sans-Bold", fontSize=8.4, leading=11, textColor=NAVY,
                   alignment=TA_CENTER, spaceAfter=0),
    "flow_cap": ps("flow_cap", fontName="Sans-Bold", fontSize=8.6, leading=11, textColor=TEAL,
                   spaceAfter=4),
}

CALLOUTS = {
    "say": ("Say it in the interview", colors.HexColor("#EEF4FF"), colors.HexColor("#1D4ED8")),
    "trap": ("Interviewer trap", colors.HexColor("#FFF1F2"), colors.HexColor("#E11D48")),
    "verify": ("Verify in your project", colors.HexColor("#FFF7ED"), colors.HexColor("#EA580C")),
    "tip": ("Tip", colors.HexColor("#ECFDF5"), colors.HexColor("#059669")),
    "key": ("Key points", colors.HexColor("#F5F3FF"), colors.HexColor("#7C3AED")),
    "study": ("Study drill", colors.HexColor("#F0F9FF"), colors.HexColor("#0369A1")),
    "interviewer": ("Interviewer question", colors.HexColor("#F8FAFC"), colors.HexColor("#334155")),
    "warning": ("Check before you rely on this", colors.HexColor("#FEF9C3"), colors.HexColor("#A16207")),
}


# ---------------------------------------------------------------- inline markup
def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def inline(text):
    # bold first, so **`code`** and **plain** both work; then split out `code` spans
    bolded = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(text))
    parts = bolded.split("`")
    out = []
    for i, seg in enumerate(parts):
        if i % 2 == 1:
            out.append('<font name="Mono" color="#0F766E">%s</font>' % seg)
        else:
            out.append(seg)
    return "".join(out)


def para(text, style="body"):
    return Paragraph(inline(text), S[style] if isinstance(style, str) else style)


# ---------------------------------------------------------------- block parser
LIST_RE = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")
CHECK_RE = re.compile(r"^[-*]\s+\[([ xX])\]\s+(.*)$")


def parse(lines):
    blocks = []
    cur = []
    prev_blank = True

    def flush():
        nonlocal cur
        if cur:
            blocks.append(["p", " ".join(x.strip() for x in cur)])
            cur = []

    i = 0
    n = len(lines)
    while i < n:
        raw = lines[i].rstrip("\n")
        s = raw.strip()

        if s.startswith("```"):
            flush()
            lang = s[3:].strip()
            body = []
            i += 1
            while i < n and lines[i].strip() != "```":
                body.append(lines[i].rstrip("\n"))
                i += 1
            blocks.append(["code", lang, body])
            i += 1
            prev_blank = False
            continue

        if s.startswith(":::") and s != ":::":
            flush()
            head = s[3:].strip()
            name, _, arg = head.partition(" ")
            body = []
            i += 1
            while i < n and lines[i].strip() != ":::":
                body.append(lines[i].rstrip("\n"))
                i += 1
            i += 1
            if name == "flow":
                rows = [[c.strip() for c in ln.split("->")] for ln in body if ln.strip()]
                blocks.append(["flow", arg, rows])
            else:
                blocks.append(["callout", name, arg.strip(), parse(body)])
            prev_blank = False
            continue

        if s == ":::":
            i += 1
            continue

        if s == "":
            flush()
            prev_blank = True
            i += 1
            continue

        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            flush()
            blocks.append(["h%d" % len(m.group(1)), m.group(2).strip()])
            i += 1
            prev_blank = False
            continue

        if s.startswith("|"):
            flush()
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.match(r"^:?-{2,}:?$", c) for c in cells if c):
                    rows.append(cells)
                i += 1
            blocks.append(["table", rows])
            prev_blank = False
            continue

        if CHECK_RE.match(s):
            flush()
            items = []
            while i < n:
                mm = CHECK_RE.match(lines[i].strip())
                if not mm:
                    break
                items.append([mm.group(2), mm.group(1).lower() == "x"])
                i += 1
            blocks.append(["check", items])
            prev_blank = False
            continue

        lm = LIST_RE.match(raw)
        if lm and lm.group(1) == "":
            flush()
            ordered = lm.group(2)[0].isdigit()
            items = []
            while i < n:
                mm = LIST_RE.match(lines[i].rstrip("\n"))
                if mm and mm.group(1) == "":
                    items.append(mm.group(3))
                    i += 1
                elif lines[i].startswith("  ") and lines[i].strip() and items:
                    items[-1] += " " + lines[i].strip()
                    i += 1
                else:
                    break
            blocks.append(["ol" if ordered else "ul", items])
            prev_blank = False
            continue

        if s.startswith("Q: "):
            flush()
            blocks.append(["q", s[3:]])
            i += 1
            prev_blank = False
            continue

        if s.startswith("A: "):
            flush()
            blocks.append(["a", s[3:]])
            i += 1
            prev_blank = False
            continue

        # continuation of an answer, or a plain paragraph
        if not cur and not prev_blank and blocks and blocks[-1][0] == "a":
            blocks[-1][1] += " " + s
        else:
            cur.append(raw)
        prev_blank = False
        i += 1

    flush()
    return blocks


# ---------------------------------------------------------------- flowable helpers
def wrap_code(lines, width=92):
    out = []
    for ln in lines:
        if len(ln) <= width:
            out.append(ln)
            continue
        out.extend(textwrap.wrap(ln, width=width, subsequent_indent="      ",
                                 break_long_words=False, break_on_hyphens=False,
                                 drop_whitespace=False, replace_whitespace=False) or [""])
    return out


def code_block(lang, lines, output=False):
    lines = wrap_code(lines)
    bg = OUT_BG if output else CODE_BG
    edge = OUT_EDGE if output else TEAL
    style = S["out"] if output else S["code"]
    label = "OUTPUT" if output else (lang.upper() if lang else "CODE")
    chunks = [lines[k:k + 24] for k in range(0, len(lines), 24)] or [[""]]
    rows = []
    for idx, ch in enumerate(chunks):
        content = []
        if idx == 0:
            lbl_style = S["code_lbl"] if not output else ps(
                "out_lbl", fontName="Sans-Bold", fontSize=7.4, leading=9, textColor=OUT_EDGE, spaceAfter=0)
            content.append(Paragraph(esc(label), lbl_style))
            content.append(Spacer(1, 4))
        content.append(Preformatted("\n".join(ch), style))
        rows.append([content])
    t = Table(rows, colWidths=[FRAME_W])
    st = [
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("LINEBEFORE", (0, 0), (0, -1), 3, edge),
        ("TOPPADDING", (0, 0), (-1, 0), 9),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 9),
    ]
    t.setStyle(TableStyle(st))
    t.spaceBefore = 4
    t.spaceAfter = 8
    if len(lines) <= 24:
        return [KeepTogether([t])]
    return [t]


def data_table(rows):
    ncols = max(len(r) for r in rows)
    rows = [r + [""] * (ncols - len(r)) for r in rows]
    weights = []
    for c in range(ncols):
        lens = [min(len(r[c]), 90) for r in rows]
        weights.append(max(sum(lens) / len(lens), 6.0))
    total = sum(weights)
    widths = [FRAME_W * w / total for w in weights]
    minw = 2.6 * cm
    widths = [max(w, minw) for w in widths]
    scale = FRAME_W / sum(widths)
    widths = [w * scale for w in widths]
    data = []
    for ri, r in enumerate(rows):
        style = S["cell_h"] if ri == 0 else S["cell"]
        data.append([Paragraph(inline(c), style) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    st = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
        ("BOX", (0, 0), (-1, -1), 0.6, RULE),
    ]
    for ri in range(1, len(rows)):
        if ri % 2 == 0:
            st.append(("BACKGROUND", (0, ri), (-1, ri), ZEBRA))
    t.setStyle(TableStyle(st))
    t.spaceBefore = 4
    t.spaceAfter = 9
    return t


def callout(kind, arg, body_blocks):
    title, bg, accent = CALLOUTS.get(kind, CALLOUTS["tip"])
    head = arg or title
    flows = render(body_blocks)
    rows = [[Paragraph(esc(head).upper(), ps("ct", fontName="Sans-Bold", fontSize=8.2, leading=11,
                                              textColor=accent, spaceAfter=0))]]
    for f in flows:
        rows.append([f])
    t = Table(rows, colWidths=[FRAME_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.2, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 13),
        ("RIGHTPADDING", (0, 0), (-1, -1), 12),
        ("TOPPADDING", (0, 0), (-1, -1), 1.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5),
        ("TOPPADDING", (0, 0), (-1, 0), 9),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 9),
    ]))
    t.spaceBefore = 6
    t.spaceAfter = 10
    if len(rows) <= 3:
        return [KeepTogether([t])]
    return [t]


def flow_diagram(caption, rows):
    out = []
    if caption:
        out.append(Paragraph(esc(caption), S["flow_cap"]))
    for row in rows:
        n = len(row)
        arrow_w = 0.75 * cm
        box_w = (FRAME_W - arrow_w * (n - 1)) / n
        cells, widths = [], []
        for k, label in enumerate(row):
            cells.append(Paragraph(inline(label), S["flow_box"]))
            widths.append(box_w)
            if k < n - 1:
                cells.append(Paragraph('<font name="Sans-Bold" size="13" color="#0F766E">&#8594;</font>',
                                       ps("arr", alignment=TA_CENTER, leading=14, spaceAfter=0)))
                widths.append(arrow_w)
        t = Table([cells], colWidths=widths)
        st = [("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
              ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
              ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4)]
        for k in range(0, len(cells), 2):
            st.append(("BACKGROUND", (k, 0), (k, 0), TEAL_LIGHT))
            st.append(("BOX", (k, 0), (k, 0), 0.8, TEAL))
        t.setStyle(TableStyle(st))
        out.append(t)
        out.append(Spacer(1, 4))
    return [KeepTogether(out + [Spacer(1, 6)])]


def qa_group(items):
    flows = []
    for kind, text in items:
        flows.append(Paragraph(inline(text), S["q"] if kind == "q" else S["a"]))
    return [KeepTogether(flows)]


def _list_frame(items):
    rows = [[it] for it in items]
    t = Table(rows, colWidths=[FRAME_W], splitByRow=1)
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t


def render(blocks):
    out = []
    qa_buf = []

    def flush_qa():
        nonlocal qa_buf
        if qa_buf:
            out.extend(qa_group(qa_buf))
            qa_buf = []

    for b in blocks:
        kind = b[0]
        if kind in ("q", "a"):
            if kind == "q" and qa_buf and qa_buf[-1][0] == "a":
                flush_qa()
            qa_buf.append((kind, b[1]))
            continue
        flush_qa()
        if kind == "p":
            out.append(Paragraph(inline(b[1]), S["body"]))
        elif kind == "ul":
            items = [Paragraph(inline(t), S["li"], bulletText="\u2022") for t in b[1]]
            out.append(_list_frame(items))
            out.append(Spacer(1, 3))
        elif kind == "ol":
            items = [Paragraph(inline(t), S["li"], bulletText="%d." % (k + 1))
                     for k, t in enumerate(b[1])]
            out.append(_list_frame(items))
            out.append(Spacer(1, 3))
        elif kind == "check":
            items = [Paragraph(("&#9746; " if done else "&#9744; ") + inline(t),
                               ps("chk", leftIndent=6, spaceAfter=3)) for t, done in b[1]]
            out.append(KeepTogether(items))
            out.append(Spacer(1, 6))
        elif kind == "table":
            out.append(data_table(b[1]))
        elif kind == "code":
            out.extend(code_block(b[1], b[2], output=(b[1] == "output")))
        elif kind == "callout":
            out.extend(callout(b[1], b[2], b[3]))
        elif kind == "flow":
            out.extend(flow_diagram(b[1], b[2]))
        elif kind == "h3":
            out.append(CondPageBreak(3.2 * cm))
            out.append(Paragraph(inline(b[1]), S["h3"]))
        elif kind == "h4":
            out.append(Paragraph(inline(b[1]), S["h4"]))
        elif kind in ("h1", "h2"):
            raise ValueError("headings %s must be handled at top level" % kind)
    flush_qa()
    return out


# ---------------------------------------------------------------- structure
class Book(BaseDocTemplate):
    def __init__(self, filename, **kw):
        super().__init__(filename, pagesize=A4, leftMargin=MARGIN_L, rightMargin=MARGIN_R,
                         topMargin=MARGIN_T, bottomMargin=MARGIN_B, **kw)
        frame = Frame(MARGIN_L, MARGIN_B, FRAME_W, PAGE_H - MARGIN_T - MARGIN_B,
                      id="body", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[Frame(0, 0, PAGE_W, PAGE_H, id="cov", leftPadding=0,
                                                   rightPadding=0, topPadding=0, bottomPadding=0)],
                         onPage=draw_cover),
            PageTemplate(id="main", frames=[frame], onPage=draw_page),
        ])
        self.found_pages = {}

    def afterFlowable(self, flowable):
        key = getattr(flowable, "_toc_key", None)
        if key:
            self.found_pages[key] = self.page


def draw_cover(canv, doc):
    canv.saveState()
    canv.setFillColor(NAVY)
    canv.rect(0, PAGE_H * 0.44, PAGE_W, PAGE_H * 0.56, stroke=0, fill=1)
    canv.setFillColorRGB(0.12, 0.25, 0.40)
    canv.circle(PAGE_W - 30, PAGE_H - 40, 150, stroke=0, fill=1)
    canv.setFillColor(TEAL)
    canv.rect(0, PAGE_H * 0.44 - 7, PAGE_W, 7, stroke=0, fill=1)

    canv.setFillColor(TEAL_SOFT)
    canv.setFont("Sans-Bold", 9)
    canv.drawString(2.2 * cm, PAGE_H - 2.9 * cm, "PLACEMENT PREPARATION  \u00b7  SOFTWARE DEVELOPER ROLE")
    canv.setFillColor(colors.white)
    canv.setFont("Serif-Bold", 40)
    canv.drawString(2.2 * cm, PAGE_H * 0.44 + 300, "Software Developer")
    canv.drawString(2.2 * cm, PAGE_H * 0.44 + 252, "Interview Study Guide")
    canv.setFillColor(colors.HexColor("#CFE3F7"))
    canv.setFont("Sans", 11.5)
    canv.drawString(2.2 * cm, PAGE_H * 0.44 + 214,
                    "Acty System India  \u2022  Raapyd  \u2022  Campus placement preparation")
    canv.setFont("Sans", 9.5)
    canv.drawString(2.2 * cm, PAGE_H * 0.44 + 196,
                    "Coding  \u2022  Java and OOP  \u2022  SQL and DBMS  \u2022  React  \u2022  REST and Spring Boot  \u2022  Resume defence")

    x = 2.2 * cm
    for num, lab in STATS:
        canv.setFillColor(NAVY_2)
        canv.roundRect(x, PAGE_H * 0.44 + 52, 4.0 * cm, 2.5 * cm, 6, stroke=0, fill=1)
        canv.setFillColor(TEAL_SOFT)
        canv.setFont("Sans-Bold", 19)
        canv.drawString(x + 0.45 * cm, PAGE_H * 0.44 + 2.6 * cm, num)
        canv.setFillColor(colors.white)
        canv.setFont("Sans", 8.3)
        canv.drawString(x + 0.45 * cm, PAGE_H * 0.44 + 0.85 * cm, lab)
        x += 4.25 * cm

    canv.setFillColor(NAVY)
    canv.setFont("Serif-Bold", 12.5)
    canv.drawString(2.2 * cm, 6.9 * cm, "How to use this guide")
    canv.setFillColor(INK)
    canv.setFont("Serif", 10.2)
    lines = [
        "Work through the parts in order. Say each answer aloud before you read it.",
        "Defend each resume line with your own code. Do not repeat claims you cannot explain.",
        "Confirm company facts before each interview. Sources are listed in Part 8.",
    ]
    yy = 6.2 * cm
    for ln in lines:
        canv.drawString(2.2 * cm, yy, ln)
        yy -= 15
    canv.setFillColor(MUTED)
    canv.setFont("Sans", 7.8)
    canv.drawString(2.2 * cm, 2.1 * cm,
                    "Prepared for the Software Developer role only. Business Analyst and QA preparation are not included.")
    canv.restoreState()


def draw_page(canv, doc):
    canv.saveState()
    canv.setFillColor(TEAL)
    canv.rect(MARGIN_L, PAGE_H - 1.45 * cm, 0.5 * cm, 0.12 * cm, stroke=0, fill=1)
    canv.setFont("Sans-Bold", 7.6)
    canv.setFillColor(MUTED)
    canv.drawString(MARGIN_L + 0.7 * cm, PAGE_H - 1.42 * cm, "SOFTWARE DEVELOPER INTERVIEW STUDY GUIDE")
    canv.drawRightString(PAGE_W - MARGIN_R, PAGE_H - 1.42 * cm, "Acty System India  \u00b7  Raapyd")
    canv.setStrokeColor(RULE)
    canv.setLineWidth(0.6)
    canv.line(MARGIN_L, PAGE_H - 1.7 * cm, PAGE_W - MARGIN_R, PAGE_H - 1.7 * cm)
    canv.line(MARGIN_L, 1.45 * cm, PAGE_W - MARGIN_R, 1.45 * cm)
    canv.setFont("Sans", 7.8)
    canv.drawString(MARGIN_L, 1.0 * cm, "Practise every answer aloud. Verify against your own code.")
    canv.setFont("Sans-Bold", 8.4)
    canv.setFillColor(NAVY)
    canv.drawRightString(PAGE_W - MARGIN_R, 1.0 * cm, "%d" % doc.page)
    canv.restoreState()


def part_banner(num, title, subtitle):
    label = Paragraph("PART %s" % num, S["part_label"])
    head = Paragraph(inline(title), S["part_title"])
    rows = [[label], [head]]
    if subtitle:
        rows.append([Paragraph(inline(subtitle), ps("part_sub", fontSize=10.5, leading=15,
                                                    textColor=colors.HexColor("#CFE3F7"), spaceAfter=0))])
    t = Table(rows, colWidths=[FRAME_W])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), NAVY),
        ("LEFTPADDING", (0, 0), (-1, -1), 22),
        ("RIGHTPADDING", (0, 0), (-1, -1), 22),
        ("TOPPADDING", (0, 0), (0, 0), 30),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 30),
        ("LINEBELOW", (0, -1), (-1, -1), 4, TEAL),
    ]))
    return t


def chapter_opener(num, title, subtitle):
    rows = [[Paragraph("CHAPTER %d" % num, S["h2_label"])],
            [Paragraph(inline(title), S["h2"])]]
    if subtitle:
        rows.append([Paragraph(inline(subtitle), S["h2_sub"])])
    t = Table(rows, colWidths=[FRAME_W])
    t.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("LINEBELOW", (0, -1), (-1, -1), 2.2, TEAL),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 10),
    ]))
    t.spaceAfter = 14
    return t


def load_content():
    files = sorted(glob.glob(os.path.join(CONTENT, "*.md")))
    parts = []
    current = None
    for f in files:
        with open(f, encoding="utf-8") as fh:
            blocks = parse(fh.readlines())
        for b in blocks:
            if b[0] == "h1":
                m = re.match(r"^Part\s+(\w+):\s*(.*)$", b[1])
                title = m.group(2) if m else b[1]
                current = {"num": m.group(1) if m else str(len(parts) + 1), "title": title,
                           "intro": [], "chapters": []}
                parts.append(current)
            elif b[0] == "h2":
                if current is None:
                    raise ValueError("chapter before part in %s" % f)
                current["chapters"].append({"title": b[1], "subtitle": "", "blocks": []})
            else:
                if current is None:
                    raise ValueError("content before part in %s" % f)
                if current["chapters"]:
                    ch = current["chapters"][-1]
                    if ch["blocks"] == [] and b[0] == "p" and not ch["subtitle"]:
                        ch["subtitle"] = b[1]
                    else:
                        ch["blocks"].append(b)
                else:
                    current["intro"].append(b)
    return parts


def _count(blocks, kind):
    n = 0
    for b in blocks:
        if b[0] == kind:
            n += 1
        elif b[0] == "callout":
            n += _count(b[3], kind)
    return n


def count_stats(parts):
    qs = problems = chapters = 0
    for p in parts:
        for ch in p["chapters"]:
            chapters += 1
            qs += _count(ch["blocks"], "q")
            problems += sum(1 for b in ch["blocks"]
                            if b[0] == "h3" and re.match(r"^Problem\s+\d+", b[1]))
    return qs, problems, chapters


STATS = []


def build():
    global STATS
    parts = load_content()
    qs, problems, chapters = count_stats(parts)
    STATS = [("%d" % len(parts), "parts"), ("%d" % chapters, "chapters"),
             ("%d" % qs, "questions answered"), ("%d" % problems, "coding problems")]

    toc_entries = []
    global_no = 0
    for p in parts:
        toc_entries.append(("part", p["num"], p["title"], "p-%s" % p["num"]))
        for k, ch in enumerate(p["chapters"]):
            global_no += 1
            toc_entries.append(("ch", global_no, ch["title"], "c-%s-%d" % (p["num"], k)))

    # pass 1 records page numbers; pass 2 writes them into the contents
    pages = {}
    tmp_pdf = OUT_PDF + ".pass1.tmp"
    for pass_no in (1, 2):
        doc = Book(tmp_pdf if pass_no == 1 else OUT_PDF,
                   title="Software Developer Interview Study Guide",
                   author="Prepared for Harsh Zala",
                   subject="Software developer interview preparation: Acty System India and Raapyd")
        story = [NextPageTemplate("main"), PageBreak(), toc_flowable(toc_entries, pages)]
        chapter_no = 0
        for p in parts:
            story.append(PageBreak())
            banner = part_banner(p["num"], p["title"], "")
            banner._toc_key = "p-%s" % p["num"]
            story.append(banner)
            story.append(Spacer(1, 14))
            story.extend(render(p["intro"]))
            for k, ch in enumerate(p["chapters"]):
                chapter_no += 1
                story.append(PageBreak())
                opener = chapter_opener(chapter_no, ch["title"], ch["subtitle"])
                opener._toc_key = "c-%s-%d" % (p["num"], k)
                story.append(opener)
                story.extend(render(ch["blocks"]))
        doc.build(story)
        pages = dict(doc.found_pages)
    if os.path.exists(tmp_pdf):
        os.remove(tmp_pdf)
    print("wrote", OUT_PDF, "parts", len(parts), "chapters", chapters, "questions", qs,
          "problems", problems)


def toc_flowable(entries, pages):
    data = [[Paragraph("READ THIS FIRST", S["h2_label"]), ""],
            [Paragraph("What is inside", S["h2"]), ""],
            [Spacer(1, 8), ""]]
    spans = [("SPAN", (0, 0), (1, 0)), ("SPAN", (0, 1), (1, 1)), ("SPAN", (0, 2), (1, 2))]
    for kind, num, title, key in entries:
        pg = pages.get(key)
        pg_txt = "%d" % pg if pg else "00"
        if kind == "part":
            left = Paragraph("PART %s  \u00b7  %s" % (num, inline(title)), S["toc_part"])
        else:
            left = Paragraph("Chapter %d:  %s" % (num, inline(title)), S["toc_ch"])
        data.append([left, Paragraph(pg_txt, S["toc_page"])])
    t = Table(data, colWidths=[FRAME_W - 1.6 * cm, 1.6 * cm])
    st = spans + [
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("VALIGN", (0, 0), (-1, -1), "BOTTOM"),
    ]
    t.setStyle(TableStyle(st))
    return t


if __name__ == "__main__":
    build()
