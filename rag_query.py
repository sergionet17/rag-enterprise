from qdrant_client import QdrantClient
import ollama

qdrant = QdrantClient(host="localhost", port=6333)
COLLECTION = "arquitectura_sura"

def buscar_contexto(pregunta):
    embedding = ollama.embeddings(
        model="nomic-embed-text",
        prompt=pregunta
    )["embedding"]
    
    resultados = qdrant.query_points(
        collection_name=COLLECTION,
        query=embedding,
        limit=5
    ).points
    
    contexto = "\n\n".join([r.payload["text"] for r in resultados])
    return contexto

def preguntar(pregunta):
    contexto = buscar_contexto(pregunta)
    
    print(f"\n--- CONTEXTO ---\n{contexto}\n----------------\n")
    
    prompt = f"""Usa el siguiente contexto para responder la pregunta.
Si no encuentras la respuesta en el contexto, dilo claramente.

Contexto:
{contexto}

Pregunta: {pregunta}
"""
    
    respuesta = ollama.chat(
        model="llama3.2:3b",
        messages=[{"role": "user", "content": prompt}]
    )
    
    return respuesta.message.content

print("🤖 RAG listo. Escribe tu pregunta (ctrl+c para salir)\n")
while True:
    pregunta = input("Tú: ")
    respuesta = preguntar(pregunta)
    print(f"\nIA: {respuesta}\n")