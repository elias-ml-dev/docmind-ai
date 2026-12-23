from src.config import RAW_DIR
from src.extraction import extract_pdf
from src.chunking import process_pages
from src.embeddings import load_model, generate_embeddings
from src.vector_store import create_client, get_collection, store_chunks
from src.retrieval import search_documents
from src.generation import (
    create_gemini_client,
    build_context,
    generate_answer
)

def index_document(file_path, model, collection):
    pages = extract_pdf(file_path)

    chunks = process_pages(pages)

    embeddings = generate_embeddings(chunks, model)

    store_chunks(collection, chunks, embeddings)

    return len(chunks)

def ask_question(question, model, collection, gemini_client):
    results = search_documents(question, model, collection)

    context = build_context(results)

    answer = generate_answer(question, context, gemini_client)

    return answer

if __name__ == "__main__":
    model = load_model()

    db_client = create_client()
    collection = get_collection(db_client)

    gemini_client = create_gemini_client()

    file_path = RAW_DIR / "documento_teste.pdf"

    total_chunks = index_document(
        file_path,
        model,
        collection
    )

    print(f"Chunks processados: {total_chunks}")

    question = "Qual é o tipo de letra e o tamanho da fonte do texto do artigo completo?"

    answer = ask_question(
        question,
        model,
        collection,
        gemini_client
    )

    print(f"\nPergunta: {question}")
    print(f"\nResposta:\n{answer}")