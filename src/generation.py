import os
from dotenv import load_dotenv
from google import genai

from src.config import GEMINI_MODEL
from src.embeddings import load_model
from src.vector_store import create_client, get_collection
from src.retrieval import search_documents
from src.prompts import build_prompt

load_dotenv()


def create_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Chave da API Gemini não encontrada.")

    return genai.Client(api_key=api_key)


def build_context(results):
    contexts = []

    for index, document in enumerate(results["documents"][0]):
        metadata = results["metadatas"][0][index]

        contexts.append(
            f"Documento: {metadata['source']}\n"
            f"Página: {metadata['page']}\n"
            f"Conteúdo: {document}"
        )

    return "\n\n".join(contexts)


def generate_answer(question, context, client):
    prompt = build_prompt(question, context)

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    return response.text


if __name__ == "__main__":
    model = load_model()

    db_client = create_client()
    collection = get_collection(db_client)

    gemini_client = create_gemini_client()

    question = "Qual é o valor da inscrição no evento?"

    results = search_documents(question, model, collection)
    context = build_context(results)

    answer = generate_answer(question, context, gemini_client)

    print(f"\nPergunta: {question}")
    print(f"\nResposta:\n{answer}")