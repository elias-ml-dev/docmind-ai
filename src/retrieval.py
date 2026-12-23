from src.config import TOP_K
from src.embeddings import load_model
from src.vector_store import create_client, get_collection


def search_documents(question, model, collection, top_k=TOP_K):
    question_embedding = model.encode(
        question,
        normalize_embeddings=True
    )

    results = collection.query(
        query_embeddings=[question_embedding.tolist()],
        n_results=top_k
    )

    return results


if __name__ == "__main__":
    model = load_model()

    client = create_client()
    collection = get_collection(client)

    question = "Qual é o tipo de letra e o tamanho da fonte do texto do artigo completo?"

    results = search_documents(question, model, collection)

    print(f"Pergunta: {question}")

    for index, document in enumerate(results["documents"][0]):
        metadata = results["metadatas"][0][index]
        distance = results["distances"][0][index]

        print(f"\nResultado {index + 1}")
        print(f"Documento: {metadata['source']}")
        print(f"Página: {metadata['page']}")
        print(f"Distância: {distance:.4f}")
        print(f"Texto: {document}")
        print("-" * 60)