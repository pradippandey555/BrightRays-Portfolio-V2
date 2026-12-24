import html
import io
import re

from fpdf import FPDF


def pdf_safe(text):
    replacements = {
        "\u2014": "-",
        "\u2013": "-",
        "\u2018": "'",
        "\u2019": "'",
        "\u201c": '"',
        "\u201d": '"',
        "\u2022": "-",
        "\u00a0": " ",
        "\u2192": "->",
        "\u2026": "...",
    }
    for source, target in replacements.items():
        text = text.replace(source, target)
    return text.encode("latin-1", errors="replace").decode("latin-1")


def render_markdown(markdown_text):
    lines = markdown_text.replace("\r\n", "\n").split("\n")
    html_parts = []
    in_code = False
    code_lines = []
    in_ul = False
    in_ol = False
    in_table = False
    paragraph = []

    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul:
            html_parts.append("</ul>")
            in_ul = False
        if in_ol:
            html_parts.append("</ol>")
            in_ol = False

    def close_table():
        nonlocal in_table
        if in_table:
            html_parts.append("</table>")
            in_table = False

    def flush_paragraph():
        nonlocal paragraph
        if paragraph:
            text = " ".join(paragraph).strip()
            if text:
                html_parts.append(f"<p>{inline(text)}</p>")
            paragraph = []

    def inline(text):
        escaped = html.escape(text)
        escaped = re.sub(r"`([^`]+)`", r"<code>\1</code>", escaped)
        escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
        escaped = re.sub(
            r"\[([^\]]+)\]\((https?://[^)]+)\)",
            r'<a href="\2" target="_blank" rel="noopener noreferrer">\1</a>',
            escaped,
        )
        return escaped

    for raw in lines:
        line = raw.rstrip()
        if line.startswith("```"):
            flush_paragraph()
            close_lists()
            close_table()
            if in_code:
                html_parts.append("<pre><code>" + html.escape("\n".join(code_lines)) + "</code></pre>")
                code_lines = []
                in_code = False
            else:
                in_code = True
            continue
        if in_code:
            code_lines.append(raw)
            continue
        if not line.strip():
            flush_paragraph()
            close_lists()
            close_table()
            continue
        if line.startswith("# "):
            flush_paragraph()
            close_lists()
            close_table()
            html_parts.append(f"<h1>{inline(line[2:])}</h1>")
            continue
        if line.startswith("## "):
            flush_paragraph()
            close_lists()
            close_table()
            html_parts.append(f"<h2>{inline(line[3:])}</h2>")
            continue
        if line.startswith("### "):
            flush_paragraph()
            close_lists()
            close_table()
            html_parts.append(f"<h3>{inline(line[4:])}</h3>")
            continue
        if line.startswith("|") and line.endswith("|"):
            flush_paragraph()
            close_lists()
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if all(set(cell) <= set("-: ") and cell for cell in cells):
                continue
            if not in_table:
                html_parts.append("<table>")
                in_table = True
                tag = "th"
            else:
                tag = "td"
            row = "".join(f"<{tag}>{inline(cell)}</{tag}>" for cell in cells)
            html_parts.append(f"<tr>{row}</tr>")
            continue
        close_table()
        if line.startswith("- "):
            flush_paragraph()
            if in_ol:
                html_parts.append("</ol>")
                in_ol = False
            if not in_ul:
                html_parts.append("<ul>")
                in_ul = True
            html_parts.append(f"<li>{inline(line[2:])}</li>")
            continue
        numbered = re.match(r"^(\d+)\.\s+(.*)$", line)
        if numbered:
            flush_paragraph()
            if in_ul:
                html_parts.append("</ul>")
                in_ul = False
            if not in_ol:
                html_parts.append("<ol>")
                in_ol = True
            html_parts.append(f"<li>{inline(numbered.group(2))}</li>")
            continue
        close_lists()
        html_parts.append(f"<p>{inline(line.strip())}</p>")

    flush_paragraph()
    close_lists()
    if in_code:
        html_parts.append("<pre><code>" + html.escape("\n".join(code_lines)) + "</code></pre>")
    if in_table:
        html_parts.append("</table>")
    return "\n".join(html_parts)


def markdown_to_pdf(title, markdown_text):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", "B", 18)
    pdf.multi_cell(0, 10, pdf_safe(title))
    pdf.ln(4)

    in_code = False
    for raw in markdown_text.replace("\r\n", "\n").split("\n"):
        line = raw.rstrip()
        if line.startswith("```"):
            in_code = not in_code
            continue
        safe = pdf_safe(line)
        safe = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1 (\2)", safe)
        if in_code:
            pdf.set_font("Courier", size=9)
            pdf.set_fill_color(240, 240, 240)
            pdf.multi_cell(0, 5, safe if safe else " ", fill=True)
            continue
        if not safe.strip():
            pdf.ln(2)
            continue
        if safe.startswith("# "):
            pdf.ln(3)
            pdf.set_font("Arial", "B", 16)
            pdf.set_text_color(15, 118, 110)
            pdf.multi_cell(0, 8, safe[2:])
            pdf.set_text_color(0, 0, 0)
        elif safe.startswith("## "):
            pdf.ln(2)
            pdf.set_font("Arial", "B", 13)
            pdf.multi_cell(0, 7, safe[3:])
        elif safe.startswith("### "):
            pdf.set_font("Arial", "B", 12)
            pdf.multi_cell(0, 7, safe[4:])
        elif safe.startswith("|") and safe.endswith("|"):
            pdf.set_font("Arial", size=9)
            cells = [cell.strip() for cell in safe.strip("|").split("|")]
            if all(set(cell) <= set("-: ") and cell for cell in cells):
                continue
            pdf.multi_cell(0, 5, " | ".join(cells))
        elif safe.startswith("- "):
            pdf.set_font("Arial", size=11)
            pdf.multi_cell(0, 6, "- " + safe[2:])
        elif safe[:3].rstrip(".").isdigit() and ". " in safe[:5]:
            pdf.set_font("Arial", size=11)
            pdf.multi_cell(0, 6, safe)
        else:
            pdf.set_font("Arial", size=11)
            pdf.multi_cell(0, 6, safe)

    pdf.set_y(-15)
    pdf.set_font("Arial", "I", 8)
    pdf.cell(0, 10, f"Page {pdf.page_no()}  |  Pradip Pandey Portfolio", align="C")

    buffer = io.BytesIO()
    output = pdf.output(dest="S")
    if isinstance(output, str):
        output = output.encode("latin-1", errors="replace")
    buffer.write(output)
    buffer.seek(0)
    return buffer
