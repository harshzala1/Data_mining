#!/usr/bin/env python3
"""Combines the study guide and the Java book into one PDF with an index page and bookmarks.

Run from the repository root:  /tmp/pdfenv/bin/python deliverables/make_pack.py
"""
import io, os
from pypdf import PdfReader, PdfWriter
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("Sans", FD + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", FD + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", FD + "DejaVuSerif-Bold.ttf"))

guide = PdfReader(os.path.join(ROOT, "interview_study_guide", "Software_Developer_Interview_Study_Guide.pdf"))
book = PdfReader(os.path.join(ROOT, "interview_prep_book", "Fresher_CSE_Interview_Prep_Book.pdf"))
ng, nb = len(guide.pages), len(book.pages)
g_start, g_end = 2, 1 + ng
b_start, b_end = g_end + 1, g_end + nb
total = 1 + ng + nb

buf = io.BytesIO()
W, H = A4
c = canvas.Canvas(buf, pagesize=A4)
c.setFillColorRGB(0.12, 0.23, 0.37); c.rect(0, H - 150, W, 150, stroke=0, fill=1)
c.setFillColorRGB(1, 1, 1); c.setFont("Serif-Bold", 26); c.drawString(60, H - 95, "Interview Preparation Pack")
c.setFont("Sans", 11); c.setFillColorRGB(0.8, 0.88, 0.95)
c.drawString(60, H - 120, "Software Developer campus interviews: study guide and Java book")
y = H - 200
c.setFillColorRGB(0.12, 0.23, 0.37); c.setFont("Sans-Bold", 13); c.drawString(60, y, "What is in this file"); y -= 30
rows = [
    ("PART A", f"pages {g_start}-{g_end}", "Software Developer Interview Study Guide",
     "Day-by-day plan, coding practice, Java and OOP, SQL and DBMS, React, REST, Spring Boot, ASP.NET Core, "
     "resume defence and traps, company notes, mock questions, and CRUD code (Chapter 29 and Attachments A and B)."),
    ("PART B", f"pages {b_start}-{b_end}", "Fresher CSE Interview Preparation Book",
     "200 interview questions, 50 tricky output questions, 30 coding problems with solutions, architecture "
     "diagrams, common mistakes, and verification notes."),
]
for tag, pages, title, desc in rows:
    c.setFont("Sans-Bold", 10); c.setFillColorRGB(0.06, 0.48, 0.42); c.drawString(60, y, tag + "  \u00b7  " + pages); y -= 16
    c.setFont("Sans-Bold", 12); c.setFillColorRGB(0.12, 0.23, 0.37); c.drawString(60, y, title); y -= 17
    c.setFont("Sans", 9.5); c.setFillColorRGB(0.2, 0.25, 0.32)
    line = ""
    for word in desc.split():
        t = (line + " " + word).strip()
        if pdfmetrics.stringWidth(t, "Sans", 9.5) > W - 120:
            c.drawString(60, y, line); y -= 13; line = word
        else:
            line = t
    c.drawString(60, y, line); y -= 34
c.setFont("Sans", 9); c.setFillColorRGB(0.4, 0.45, 0.5)
c.drawString(60, 80, f"Total: {total} pages. Page 1 is this index. The C# CRUD files are in the code/ folder next to this PDF.")
c.showPage(); c.save(); buf.seek(0)

w = PdfWriter()
w.add_page(PdfReader(buf).pages[0])
w.add_outline_item(title="Part A: Software Developer Interview Study Guide", page_number=1)
for p in guide.pages:
    w.add_page(p)
w.add_outline_item(title="Part B: Fresher CSE Interview Preparation Book", page_number=g_end)
for p in book.pages:
    w.add_page(p)
w.add_metadata({"/Title": "Interview Preparation Pack", "/Author": "Harsh Zala"})
out = os.path.join(ROOT, "deliverables", "Interview_Preparation_Pack.pdf")
with open(out, "wb") as f:
    w.write(f)
print("wrote", out, "pages", len(w.pages), "guide", g_start, g_end, "book", b_start, b_end)
