# Arquitetura do projeto

O DocMind AI utiliza a arquitetura RAG para recuperar
informações de documentos PDF e gerar respostas contextualizadas.

## Fluxo de processamento

```mermaid
flowchart TD
    A[PDF] --> B[Extração de texto]
    B --> C[Chunking]
    C --> D[Embeddings]
    D --> E[ChromaDB]
    F[Pergunta] --> G[Embedding da pergunta]
    G --> E
    E --> H[Contexto recuperado]
    H --> I[LLM - Planejado]
    I --> J[Resposta]
```

## Módulos

| Arquivo | Responsabilidade |
|---|---|
| extraction.py | Extração de texto dos PDFs |
| chunking.py | Divisão de textos com overlap |
| embeddings.py | Geração de vetores |
| vector_store.py | Armazenamento vetorial |
| retrieval.py | Busca semântica |

## Decisões técnicas

- Poetry para gerenciamento de dependências.
- Sentence Transformers pela execução local e suporte ao português.
- ChromaDB para armazenamento persistente e busca vetorial.
- Organização modular para facilitar manutenção e testes.