def load_text(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


raw_text = load_text("messy_practice.txt")

import re


def clean_text(text: str) -> str:

    # removing the lines in the file
    soome = re.compile(r"[=._|-]{3,}+")
    text = soome.sub("", text)

    # removing page no page 3 of 5
    text = re.sub(r"Page\s+\d+\s+of\s+\d+", "", text, flags=re.IGNORECASE)
    # removing © 2026 Acme Learning Pvt. Ltd. All rights reserved.
    text = re.sub(
        r"©\s2026\sAcme\sLearning\sPvt\.\sLtd\.\sAll\srights\sreserved\.", "", text
    )
    # removing ACME AI Handbook  |  CONFIDENTIAL  |  Draft v2.3
    text = re.sub(
        r"ACME\sAI\sHandbook\s{2}[|]\s{2}CONFIDENTIAL\s{2}[|]\s{2}Draft v2.3", "", text
    )

    # removing |
    text = re.sub(r"[|]", "", text)

    # Remove excessive whitespace and normalize line breaks
    text = re.sub(r"\n{3,}", "\n\n", text)  # collapse 3+ newlines to 2
    text = re.sub(r"[ \t]{2,}", " ", text)  # collapse multiple spaces/tabs

    # Remove non-printable characters (common in PDFs)
    text = re.sub(r"[^\x20-\x7E\n]", " ", text)

    # Strip leading/trailing whitespace
    text = text.strip()

    print(text)


clean_text(raw_text)
