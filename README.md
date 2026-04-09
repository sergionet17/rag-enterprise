# RAG System - Arquitectura Empresarial

Sistema de consulta inteligente sobre documentación técnica empresarial usando RAG (Retrieval Augmented Generation).

## Stack técnico
- **Qdrant** - Base de datos vectorial self-hosted
- **Ollama** - LLM local (llama3.2:3b)
- **nomic-embed-text** - Modelo de embeddings
- **Python** - Script de consulta

## Arquitectura
1. Documentos indexados como vectores de 768 dimensiones
2. Búsqueda por similitud coseno en Qdrant
3. Contexto relevante pasado al LLM
4. Respuestas basadas en documentación real

## Características
- 100% self-hosted - los datos nunca salen del servidor
- Búsqueda semántica sobre documentos empresariales
- Sin dependencia de APIs externas
