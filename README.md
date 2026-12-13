
# DocMind AI

> Transforming documents into knowledge.

## Sobre o projeto

O DocMind AI é um assistente inteligente de documentos baseado em Inteligência Artificial Generativa e na arquitetura RAG (Retrieval-Augmented Generation).

O projeto tem como objetivo permitir que usuários consultem documentos PDF por meio de perguntas em linguagem natural, recebendo respostas contextualizadas e acompanhadas de referências às páginas de origem.

## Objetivos

- Extrair e processar textos de documentos PDF.
- Organizar informações e metadados.
- Implementar técnicas de chunking e embeddings.
- Armazenar informações em um banco de dados vetorial.
- Realizar buscas semânticas.
- Integrar modelos de linguagem (LLMs).
- Desenvolver uma interface interativa para consulta de documentos.

## Tecnologias

### Em utilização

- Python 3.13
- PyMuPDF
- Poetry
- Git

### Planejadas

- Sentence Transformers
- ChromaDB
- Gemini API
- Streamlit
- Pytest

## Arquitetura planejada

```mermaid
flowchart TD
    A[Documento PDF] --> B[Extração de texto]
    B --> C[Limpeza e metadados]
    C --> D[Chunking]
    D --> E[Embeddings]
    E --> F[Banco vetorial]
    G[Pergunta do usuário] --> H[Busca semântica]
    F --> H
    H --> I[LLM]
    I --> J[Resposta com referências]
```

## Estrutura atual

```text
docmind-ai/
├── app/
├── src/
│   └── extraction.py
├── data/
│   ├── raw/
│   └── vector_db/
├── docs/
├── tests/
├── evaluation/
├── .gitignore
├── pyproject.toml
├── poetry.lock
└── README.md
```

## Instalação

### Pré-requisitos

- Python 3.13
- Poetry

Instale as dependências:

```bash
poetry install --no-root
```

Adicione um documento PDF em:

```text
data/raw/documento_teste.pdf
```

Execute o script de extração:

```bash
poetry run python src/extraction.py
```

## Roadmap — V1.0

- [x] Configuração do ambiente de desenvolvimento
- [x] Organização da estrutura do projeto
- [x] Extração de texto de documentos PDF
- [x] Limpeza básica e organização de metadados
- [ ] Finalização e validação do módulo de extração
- [ ] Implementação de chunking
- [ ] Geração de embeddings
- [ ] Integração com banco de dados vetorial
- [ ] Implementação de busca semântica
- [ ] Integração com LLM e arquitetura RAG
- [ ] Desenvolvimento da interface
- [ ] Testes e avaliação
- [ ] Documentação e deploy

## Evoluções futuras

- Integração com LangChain.
- Estratégias avançadas de recuperação de informações.
- Desenvolvimento de API com FastAPI.
- Containerização com Docker.
- Automação com CI/CD.
- Integração com serviços em nuvem.

## Status

🚧 Projeto em desenvolvimento.

Atualmente, o projeto encontra-se na etapa de extração e processamento de documentos PDF.

## Autor

**Elias Santos Silva**

Estudante de Inteligência Artificial e Machine Learning e Técnico em Desenvolvimento de Sistemas.

- [GitHub](https://github.com/elias-ml-dev)
- [LinkedIn](https://linkedin.com/in/elias-santos-dev)
