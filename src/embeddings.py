from sentence_transformers import SentenceTransformer

from src.extraction import extract_pdf
from src.chunking import process_pages


def load_model():
    return SentenceTransformer(
        "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    )


def generate_embeddings(chunks, model):
    texts = [chunk["text"] for chunk in chunks]

    return model.encode(texts, normalize_embeddings=True)


if __name__ == "__main__":
    pages = extract_pdf("data/raw/documento_teste.pdf")
    chunks = process_pages(pages, chunk_size=300, overlap=60)

    model = load_model()
    embeddings = generate_embeddings(chunks, model)

    print(f"Total de chunks: {len(chunks)}")
    print(f"Dimensões dos embeddings: {embeddings.shape}")
    print(f"Limite de tokens: {model.max_seq_length}")

    exceeded = 0

    for index, chunk in enumerate(chunks):
        tokens = model.tokenizer(
            chunk["text"],
            truncation=False
        )["input_ids"]

        print(f"Chunk {index + 1}: {len(tokens)} tokens")

        if len(tokens) > model.max_seq_length:
            exceeded += 1

    print(f"\nChunks acima do limite: {exceeded}")