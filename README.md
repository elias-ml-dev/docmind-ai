# DocMind AI

Assistente inteligente de documentos utilizando Inteligência Artificial Generativa e arquitetura RAG (Retrieval-Augmented Generation).

O projeto tem como objetivo permitir que usuários realizem perguntas sobre documentos PDF em linguagem natural, recuperando informações relevantes para gerar respostas contextualizadas e fundamentadas nos documentos.

## Objetivo

Desenvolver uma aplicação de IA que explore, na prática, conceitos de processamento de documentos, embeddings, bancos vetoriais, recuperação semântica, engenharia de prompts e avaliação de sistemas RAG.

## Arquitetura

```mermaid
flowchart LR
    A[PDF] --> B[Extração]
    B --> C[Chunking]
    C --> D[Embeddings]
    D --> E[ChromaDB]
    F[Pergunta] --> G[Embedding]
    G --> E
    E --> H[Contexto]
    H --> I[LLM - Planejado]
    I --> J[Resposta]
```

## Funcionalidades implementadas

- Extração de textos de documentos PDF.
- Tratamento de arquivos inválidos e documentos sem texto.
- Divisão de textos em chunks com overlap configurável.
- Preservação de metadados, incluindo documento e página.
- Geração de embeddings com modelos pré-treinados.
- Armazenamento persistente de vetores.
- Busca por similaridade semântica.
- Experimentos de avaliação e ajuste de parâmetros.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.13 | Desenvolvimento da aplicação |
| Poetry | Gerenciamento de dependências |
| PyMuPDF | Extração de documentos PDF |
| Sentence Transformers | Geração de embeddings |
| PyTorch | Execução do modelo |
| ChromaDB | Armazenamento e busca vetorial |
| Git e GitHub | Controle de versão |

## Estratégia de embeddings

O projeto utiliza o modelo `paraphrase-multilingual-MiniLM-L12-v2`, selecionado pelo suporte multilíngue, possibilidade de execução local e geração de vetores de 384 dimensões.

## Experimentos e avaliação

Durante o desenvolvimento, foram realizados experimentos para avaliar a influência do tamanho dos chunks sobre o processamento dos embeddings.

| Configuração | Inicial | Experimental |
|---|---:|---:|
| Chunk size | 500 | 300 |
| Overlap | 100 | 60 |
| Total de chunks | 21 | 34 |
| Chunks acima do limite de tokens | 13 | 0 |

A alteração dos parâmetros eliminou o truncamento no documento de teste. Também foram identificadas limitações na recuperação semântica e a influência da formulação das perguntas sobre os resultados.

Esses experimentos representam uma avaliação inicial, que será ampliada durante o desenvolvimento.

## Estrutura do projeto

```text
docmind-ai/
├── app/
├── data/
│   ├── raw/
│   └── vector_db/
├── docs/
│   ├── arquitetura.md
│   └── experimentos.md
├── evaluation/
├── src/
│   ├── extraction.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── retrieval.py
├── tests/
├── .gitignore
├── poetry.lock
├── pyproject.toml
└── README.md
```

## Documentação

- [Arquitetura e decisões técnicas](docs/arquitetura.md)
- [Experimentos e resultados](docs/experimentos.md)

## Status do projeto

O projeto encontra-se em desenvolvimento, com o pipeline de extração, processamento, indexação e recuperação de informações implementado.

As próximas etapas incluem integração com um modelo de linguagem, engenharia de prompts, desenvolvimento da interface, testes automatizados e avaliação da qualidade das respostas.

## Autor

**Elias Santos Silva**

Estudante de Inteligência Artificial e Machine Learning e Técnico em Desenvolvimento de Sistemas.

[GitHub](https://github.com/elias-ml-dev) | [LinkedIn](https://linkedin.com/in/elias-santos-dev)