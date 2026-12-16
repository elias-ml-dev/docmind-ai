from sentence_transformers import SentenceTransformer
from src.extraction import extract_pdf
from src.chunking import process_pages


def load_model():
    return SentenceTransformer(
        "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    )


def generate_embeddings(chunks, model):
    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(texts, normalize_embeddings=True)

    return embeddings


if __name__ == "__main__":
    pages = extract_pdf("data/raw/documento_teste.pdf")
    chunks = process_pages(pages)

    model = load_model()
    embeddings = generate_embeddings(chunks, model)

    print(f"Total de chunks: {len(chunks)}")
    print(f"Dimensões dos embeddings: {embeddings.shape}")
    print(f"Primeiro embedding: {embeddings[0][:10]}")