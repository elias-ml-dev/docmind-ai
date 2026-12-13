import pymupdf
from pathlib import Path


def extract_pdf(file_path):
    document = pymupdf.open(file_path)
    pages = []

    source = Path(file_path).name

    for number, page in enumerate(document, start=1):
        text = page.get_text(sort=True)
        text = text.strip()
        text = text.replace("\uf0b7", "•")

        pages.append({
            "page": number,
            "text": text,
            "source": source
        })

    return pages


result = extract_pdf("data/raw/documento_teste.pdf")

print(result[0]["text"])
print(result[0]["source"])
print(len(result))