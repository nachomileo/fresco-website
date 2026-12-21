#!/usr/bin/env python3
"""Genera los PDF legales de public/legal a partir de content/legal/*.md.

Uso: python3 scripts/build-legal-pdfs.py

Convierte el Markdown (subconjunto: títulos, párrafos, listas, tablas,
negrita, cursiva, enlaces y código) a HTML y lo imprime a PDF con
Google Chrome en modo headless. Solo usa la biblioteca estándar.
"""

import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "content" / "legal"
OUTPUT = ROOT / "public" / "legal"
LOGO = ROOT / "public" / "branding" / "fresco-wordmark-black.png"
CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

CSS = """
@page { size: A4; margin: 22mm 20mm 20mm; }
* { box-sizing: border-box; }
body { margin: 0; color: #181817; font: 10.5pt/1.55 Arial, Helvetica, sans-serif; }
header { display: flex; justify-content: space-between; align-items: flex-end; padding-bottom: 10mm; margin-bottom: 8mm; border-bottom: 1px solid #181817; }
header img { height: 9mm; }
header span { font: 7.5pt/1.3 "SFMono-Regular", Consolas, monospace; letter-spacing: .08em; text-transform: uppercase; text-align: right; }
h1 { margin: 0 0 4mm; font-size: 24pt; line-height: 1.1; letter-spacing: -.01em; }
h2 { margin: 8mm 0 2.5mm; font-size: 13pt; break-after: avoid; }
h3 { margin: 6mm 0 2mm; font-size: 11pt; break-after: avoid; }
p, ul, ol { margin: 0 0 3mm; }
ul, ol { padding-left: 6mm; }
li { margin-bottom: 1.2mm; }
table { width: 100%; margin: 2mm 0 4mm; border-collapse: collapse; font-size: 9.5pt; break-inside: avoid; }
th, td { padding: 2mm 2.5mm; border: 1px solid #c9c7c0; text-align: left; vertical-align: top; }
th { background: #efeee9; }
a { color: #1f3fd1; text-decoration: none; }
code { font: 9pt "SFMono-Regular", Consolas, monospace; }
hr { border: 0; border-top: 1px solid #c9c7c0; margin: 6mm 0; }
"""


def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    return text


def cells(row: str) -> list[str]:
    return [cell.strip() for cell in row.strip().strip("|").split("|")]


def markdown_to_html(markdown: str) -> tuple[str, str]:
    lines = markdown.splitlines()
    out: list[str] = []
    title = ""
    paragraph: list[str] = []
    i = 0

    def flush() -> None:
        if paragraph:
            out.append(f"<p>{inline(' '.join(paragraph))}</p>")
            paragraph.clear()

    while i < len(lines):
        line = lines[i].rstrip()
        heading = re.match(r"^(#{1,3})\s+(.*)$", line)
        if not line.strip():
            flush()
        elif heading:
            flush()
            level = len(heading.group(1))
            if level == 1 and not title:
                title = heading.group(2)
            out.append(f"<h{level}>{inline(heading.group(2))}</h{level}>")
        elif line.strip() == "---":
            flush()
            out.append("<hr>")
        elif line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            flush()
            head = cells(line)
            i += 2
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(cells(lines[i]))
                i += 1
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>")
            out.extend("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>" for row in rows)
            out.append("</tbody></table>")
            continue
        elif re.match(r"^(\s*[-*]|\s*\d+\.)\s+", line) or re.match(r"^[a-z]\)\s+", line):
            flush()
            ordered = bool(re.match(r"^\s*\d+\.", line))
            lettered = bool(re.match(r"^[a-z]\)", line))
            tag = "ol" if ordered else "ul"
            style = ' style="list-style: none; padding-left: 0"' if lettered else ""
            items = []
            while i < len(lines) and (re.match(r"^(\s*[-*]|\s*\d+\.)\s+", lines[i]) or re.match(r"^[a-z]\)\s+", lines[i])):
                item = lines[i].strip()
                item = item if lettered else re.sub(r"^([-*]|\d+\.)\s+", "", item)
                items.append(f"<li>{inline(item)}</li>")
                i += 1
            out.append(f"<{tag}{style}>" + "".join(items) + f"</{tag}>")
            continue
        else:
            paragraph.append(line.strip())
        i += 1
    flush()
    return title, "\n".join(out)


def build(source: Path) -> Path:
    title, body = markdown_to_html(source.read_text(encoding="utf-8"))
    document = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>{html.escape(title)} · fresco.</title><style>{CSS}</style></head>
<body><header><img src="{LOGO.as_uri()}" alt="fresco."><span>FRESCA, PINTURA Y BARRO, S.L.L.<br>fresco.art · info@fresco.art</span></header>
{body}
</body></html>"""
    OUTPUT.mkdir(parents=True, exist_ok=True)
    target = OUTPUT / f"{source.stem}.pdf"
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / f"{source.stem}.html"
        page.write_text(document, encoding="utf-8")
        subprocess.run(
            [str(CHROME), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
             "--allow-file-access-from-files", f"--print-to-pdf={target}", page.as_uri()],
            check=True, capture_output=True,
        )
    return target


def main() -> int:
    if not CHROME.exists():
        print(f"No se encuentra Google Chrome en {CHROME}", file=sys.stderr)
        return 1
    for source in sorted(SOURCE.glob("*.md")):
        target = build(source)
        print(f"{target.relative_to(ROOT)}  ({target.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
