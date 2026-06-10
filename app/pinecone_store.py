import os
from dotenv import load_dotenv
load_dotenv()
from pinecone import Pinecone

PINECONE_API_KEY=os.getenv("PINECONE_API_KEY")
PINECONE_INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")
pc=Pinecone(api_key=PINECONE_API_KEY)
index=pc.Index(PINECONE_INDEX_NAME)

def upsert_vectors(vectors):
    index.upsert(vectors=vectors)


def search(query_embedding):
    return index.query(
        vector=query_embedding,
        top_k=5,
        include_metadata=True
    )