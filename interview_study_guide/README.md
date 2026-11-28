# Software Developer Interview Study Guide

Study material for software developer campus interviews.

- **Deliverable:** `Software_Developer_Interview_Study_Guide.pdf` (A4, 8 parts, 29 chapters, Appendix on sources and verification)
- **Scope:** Software Developer role only. Business Analyst and QA preparation are excluded.
- **Contents:** coding practice (18 problems with Java solutions and expected output), Java and OOP, SQL and DBMS (sample tables, queries run on SQLite), React, REST, Spring Boot track, ASP.NET Core (MVC and Web API CRUD code to read), resume defence and resume traps, company notes, mock question bank, final checklist.

## Layout

| Path | Purpose |
|---|---|
| `content/*.md` | Study guide source, one file per part. `# Part N:` starts a part; `## Title` starts a numbered chapter. |
| `tools/build_guide.py` | ReportLab builder. Computes the contents page, chapter numbers and the cover counts from the content. Kept in `tools/` because snapshots exclude folders named `build`. |
| `verify/sql_guide_check.py` | Runs every SQL example against SQLite and asserts the printed results. |
| `verify/java_and_algo_check.py` | Parses every Java block with javalang and compares each coding problem's output with a Python mirror. |
| `verify/react_check.mjs` | Compiles every JSX block with esbuild and renders the components with react-dom/server. |
| `verify/*_output.txt` | Saved results of the three checks above. |

## Rebuild

```
python3 tools/build_guide.py          # needs reportlab and the DejaVu fonts in /usr/share/fonts/truetype/dejavu/
```

## Verify

```
python3 verify/sql_guide_check.py
python3 verify/java_and_algo_check.py
REACT_DIR=<dir with react@19, react-dom@19, esbuild@0.25> node verify/react_check.mjs
```

## Limits

- Java was not compiled or run (no JDK available). The Java check is a syntax parse plus Python mirrors of the Part 2 algorithms. The javalang parser does not support Java records, so the one `record` block is reviewed by reading.
- Spring Boot and ASP.NET Core code was reviewed by reading only (no Spring project or .NET SDK).
- Company descriptions come from public pages and may change. Check each company's website before the interview.
