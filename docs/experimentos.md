# Experimentos

## Configuração

- Documento de teste: 3 páginas.
- Modelo: paraphrase-multilingual-MiniLM-L12-v2.
- Dimensões: 384.
- Limite de tokens: 128.

## Comparação de chunking

| Métrica | Inicial | Experimental |
|---|---:|---:|
| Chunk size | 500 | 300 |
| Overlap | 100 | 60 |
| Total de chunks | 21 | 34 |
| Chunks acima do limite | 13 | 0 |

## Recuperação semântica

| Experimento | Resultado |
|---|---|
| 500 caracteres e pergunta original | Resposta na 7ª posição |
| 300 caracteres e pergunta original | Resposta fora do Top 3 |
| 300 caracteres e pergunta reformulada | Resposta na 2ª posição |

## Conclusão

A redução do tamanho dos chunks eliminou o truncamento
no documento de teste, mas não garantiu melhor recuperação.

A reformulação da pergunta apresentou um resultado mais
relevante nesse experimento.

A configuração de 300 caracteres e overlap de 60 foi
adotada provisoriamente para continuidade do projeto.

Será necessário avaliar outros documentos e perguntas.