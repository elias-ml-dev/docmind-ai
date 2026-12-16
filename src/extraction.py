import pymupdf
from pathlib import Path


def extract_pdf(file_path):
    pages = []
    source = Path(file_path).name

    with pymupdf.open(file_path) as document:

        for number, page in enumerate(document, start=1):
            text = page.get_text(sort=True)
            text = text.strip()
            text = text.replace("\uf0b7", "•")

            if not text:
                continue

            pages.append({
                "page": number,
                "text": text,
                "source": source
            })

    return pages

if __name__ == "__main__":
    try:
        result = extract_pdf("data/raw/documento_teste.pdf")

        if not result:
            print("Nenhum texto encontrado no documento.")
        else:
            print(result[0]["text"])
            print(result[0]["source"])
            print(len(result))

    except pymupdf.FileNotFoundError:
        print("Erro: arquivo PDF não encontrado.")

    except pymupdf.FileDataError:
        print("Erro: arquivo PDF inválido ou corrompido.")