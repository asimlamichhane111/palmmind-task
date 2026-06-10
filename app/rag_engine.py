from app.embeddings import get_embedding
from app.pinecone_store import search

def retrieve_context(question):
    query_embedding=get_embedding(question)
    results=search(query_embedding)
    context=""

    for match in results["matches"]:
        context+=match["metadata"]["text"]+"\n"
        return context