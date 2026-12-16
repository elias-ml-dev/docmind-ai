from pathlib import Path
import chromadb

from src.extraction import extract_pdf
from src.chunking import process_pages
from src.embeddings import load_model, generate_embeddings


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "vector_db"


def create_client():
    return chromadb.PersistentClient(path=str(DB_PATH))


def get_collection(client, name="documents_300"):
    return client.get_or_create_collection(name=name)


def store_chunks(collection, chunks, embeddings):
    ids = []
    documents = []
    metadatas = []

    for index, chunk in enumerate(chunks):
        ids.append(f"{chunk['source']}_{index}")
        documents.append(chunk["text"])

        metadatas.append({
            "page": chunk["page"],
            "source": chunk["source"]
        })

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )


if __name__ == "__main__":
    pages = extract_pdf("data/raw/documento_teste.pdf")
    chunks = process_pages(pages, chunk_size=300, overlap=60)

    model = load_model()
    embeddings = generate_embeddings(chunks, model)

    client = create_client()
    collection = get_collection(client, name="documents_300")

    store_chunks(collection, chunks, embeddings)

    print(f"Coleção: {collection.name}")
    print(f"Total de registros: {collection.count()}")