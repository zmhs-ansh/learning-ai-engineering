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


import re

"""Cleaning the Raw Text
Once you've extracted text, what you actually have is a mess. PDF extraction
 typically drags along page headers, footers, page numbers, weird Unicode characters,
   and OCR artifacts. Word documents include revision tracking artifacts. Even plain 
   text files carry inconsistent whitespace and encoding quirks.

Cleaning is about removing noise that would confuse the embedding model and pollute your
 retrieval results."""


def clean_text(text: str) -> str:
    # Remove page number patterns like "Page 12 of 89" or "- 12 -"
    text = re.sub(r"Page\s+\d+\s+of\s+\d+", "", text, flags=re.IGNORECASE)
    text = re.sub(r"-\s*\d+\s*-", "", text)

    # Remove excessive whitespace and normalize line breaks
    text = re.sub(r"\n{3,}", "\n\n", text)  # collapse 3+ newlines to 2
    text = re.sub(r"[ \t]{2,}", " ", text)  # collapse multiple spaces/tabs

    # Remove non-printable characters (common in PDFs)
    text = re.sub(r"[^\x20-\x7E\n]", " ", text)

    """The regex [^\x20-\x7e\n] strips everything that isn't a standard printable ASCII
      character or a newline. This is intentionally aggressive. If you're working with documents 
      in languages other than English, switch to [^\u0020-\uffff\n] to preserve Unicode characters
     while still removing control characters and null bytes."""

    # Strip leading/trailing whitespace
    text = text.strip()

    return text


"""Normalizing Formatting
Legal documents and academic papers love inconsistent formatting: random ALL
 CAPS sections, inconsistent hyphenation across line breaks, and bullet points
   rendered as weird characters. A few more cleaning passes:
"""


def normalize_formatting(text: str) -> str:
    # Fix hyphenated line breaks (word split across two lines in PDFs)
    # "confi-\ndential" → "confidential"
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)

    # Replace bullet point artifacts with standard dashes
    text = re.sub(r"[•●▪▸◦]", "-", text)

    # Normalize smart quotes to standard quotes
    text = text.replace("\u201c", '"').replace("\u201d", '"')
    text = text.replace("\u2018", "'").replace("\u2019", "'")

    return text
