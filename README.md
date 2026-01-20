📚 RAG Pipeline — PDF to Qdrant

Este repositório contém a implementação de um pipeline de RAG (Retrieval-Augmented Generation), mostrando na prática como transformar documentos em uma base vetorial consultável.

O fluxo implementado é:
- Extração de texto a partir de arquivos PDF
- Criação de chunks com controle de tamanho e overlap
- Geração de embeddings para cada chunk
- Armazenamento dos vetores no banco vetorial Qdrant

O objetivo do projeto é demonstrar de forma simples e didática como preparar dados para sistemas de busca semântica e RAG, servindo como base para aplicações que utilizam LLMs com contexto externo.

🔄 Pipeline
PDF → Extração de texto → Chunking (com overlap) → Embeddings → Qdrant

🎯 Objetivo

Este repositório foi criado para:

- Demonstrar como funciona um RAG na prática
- Servir como base para projetos reais
- Facilitar o entendimento do fluxo de indexação vetorial
- Mostrar como preparar dados para busca semântica

🛠 Tecnologias
- Python
- Qdrant
- Langchain
- Modelo de embedding (text-embedding-3-small - openai)
