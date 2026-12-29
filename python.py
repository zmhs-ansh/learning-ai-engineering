def load_text_file(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


raw_text = load_text_file("text.txt")

from docx import Document


def load_docx(filepath: str) -> str:
    doc = Document(filepath)
    paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
    return "\n\n".join(paragraphs)


raw_text = load_docx("task 1.docx")

import pymupdf


def load_pdf(filepath: str) -> list[dict]:
    """
    Returns a list of dicts, one per page:
    {"page": int, "text": str, "source": str}
    """
    doc = pymupdf.open(filepath)
    pages = []
    for page_num, page in enumerate(doc):
        text = page.get_text()
        pages.append({"page": page_num + 1, "text": text, "source": filepath})
    return pages


pdf_pages = load_pdf("pdf.pdf")
# print(pdf_pages[0]["text"][:500])
