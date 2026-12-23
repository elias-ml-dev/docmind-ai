import chromadb

from src.config import (
    DB_PATH,
    COLLECTION_NAME,
    RAW_DIR,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)

from src.extraction import extract_pdf
from src.chunking import process_pages
from src.embeddings import load_model, generate_embeddings


def create_client():
    return chromadb.PersistentClient(path=str(DB_PATH))


def get_collection(client, name=COLLECTION_NAME):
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
    pages = extract_pdf(RAW_DIR / "documento_teste.pdf")

    chunks = process_pages(
        pages,
        chunk_size=CHUNK_SIZE,
        overlap=CHUNK_OVERLAP
    )

    model = load_model()
    embeddings = generate_embeddings(chunks, model)

    client = create_client()
    collection = get_collection(client)

    store_chunks(collection, chunks, embeddings)

    print(f"Coleção: {collection.name}")
    print(f"Total de registros: {collection.count()}")