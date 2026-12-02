from io import BytesIO
from docx import Document

SECTION_TITLES = {
    "blog": "SEO Blog Post",
    "social": "Social Media Captions",
    "email": "Email Subject Lines",
    "ads": "Ad Copy",
}


def add_text(doc, text):
    """Add AI text to the Word file, turning markdown symbols into clean formatting."""
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            doc.add_heading(line.lstrip("#").strip().replace("**", ""), level=2)
        elif line.startswith(("* ", "- ")):
            doc.add_paragraph(line[2:].replace("**", ""), style="List Bullet")
        else:
            doc.add_paragraph(line.replace("**", ""))


def build_docx(results, product, tone):
    """Build a Word file from the results dictionary and return it as bytes."""
    doc = Document()
    doc.add_heading("AI Content & Marketing Copy", level=0)
    doc.add_paragraph(f"Product: {product}")
    doc.add_paragraph(f"Tone: {tone}")

    for kind, title in SECTION_TITLES.items():
        if kind in results:
            doc.add_heading(title, level=1)
            add_text(doc, results[kind])

    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer