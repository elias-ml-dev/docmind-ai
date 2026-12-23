from src.config import CHUNK_SIZE, CHUNK_OVERLAP, RAW_DIR
from src.extraction import extract_pdf


def create_chunks(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):

    if chunk_size <= 0:
        raise ValueError("O tamanho do chunk deve ser maior que zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("O overlap deve ser maior ou igual a zero e menor que o tamanho do chunk.")

    chunks = []
    step = chunk_size - overlap

    for start in range(0, len(text), step):
        chunk = text[start:start + chunk_size]

        chunks.append(chunk)

        if start + chunk_size >= len(text):
            break

    return chunks


def process_pages(pages, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    all_chunks = []

    for page in pages:
        chunks = create_chunks(page["text"], chunk_size, overlap)

        for chunk in chunks:
            all_chunks.append({
                "text": chunk,
                "page": page["page"],
                "source": page["source"]
            })

    return all_chunks


if __name__ == "__main__":
    pages = extract_pdf(RAW_DIR / "documento_teste.pdf")

    chunks = process_pages(pages)

    print(chunks[0])
    print(f"Total de chunks: {len(chunks)}")