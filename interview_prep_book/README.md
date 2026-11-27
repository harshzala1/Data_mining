# Fresher CSE Interview Preparation Book

A professional PDF interview guide for B.Tech CSE freshers covering Core Java, OOP, Collections, Exception Handling, Multithreading, SQL, React.js, REST APIs and ASP.NET Core.

- **Deliverable:** `Fresher_CSE_Interview_Prep_Book.pdf` (106 pages, 13 chapters plus front matter and Appendix A)
- **Contents:** 200 interview questions (Chapters 2 to 10), 50 tricky output questions (Chapter 11), 30 coding problems with solutions (Chapter 12), architecture diagrams, real-world examples and common mistakes in each chapter.

## Layout

| Path | Purpose |
|---|---|
| `content/*.md` | Book source, one file per chapter. `00_` files are front matter. |
| `build/build_book.py` | ReportLab builder: cover, table of contents, headers, callouts, code blocks, vector diagrams |
| `verify/` | Verification scripts and their saved outputs (see Appendix A of the book) |
| `Fresher_CSE_Interview_Prep_Book.pdf` | Generated output |

## Rebuild

Requires Python 3 with `reportlab` and the DejaVu fonts (`/usr/share/fonts/truetype/dejavu/`).

```
python3 build/build_book.py
```

## Verify

```
python3 verify/check_code_blocks.py   # Java parse check (javalang) + SQL solutions on SQLite
python3 verify/sql_check.py           # Chapter 7 and tricky SQL outputs on SQLite
NODE_PATH=<dir with react@19, react-dom@19, esbuild> node verify/check_react_blocks.js
```

`check_code_blocks.py` exits with status 1 by design: three Java fragments in Chapter 11 mix class members and statements, which the parser cannot read as a unit. They were reviewed by hand (see the saved output in `verify/code_check_output.txt`).

Java tricky outputs and coding solutions were not compiled or run, because no JDK was available when the book was built. See Appendix A.
