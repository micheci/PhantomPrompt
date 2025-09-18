# services/qdrant_client.py
from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams
from sentence_transformers import SentenceTransformer

# Initialize Qdrant client (local)
client = QdrantClient(url="http://127.0.0.1:6333")

# Name of your collection
COLLECTION_NAME = "prompts"

# Create collection if it doesn't exist
if COLLECTION_NAME not in [c.name for c in client.get_collections().collections]:
    client.recreate_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=384, distance="Cosine")  # embedding size depends on model
    )

# Initialize embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_text(text: str):
    return model.encode(text).tolist()

def upsert_prompt(id: int, prompt: str, risk: str):
    vector = embed_text(prompt)
    client.upsert(
        collection_name=COLLECTION_NAME,
        points=[
            {
                "id": id,  # now integer
                "vector": vector,
                "payload": {"prompt": prompt, "risk": risk}
            }
        ]
    )


def search_similar_prompts(prompt: str, top_k: int = 3):
    vector = embed_text(prompt)
    results = client.search(
        collection_name=COLLECTION_NAME,
        query_vector=vector,
        limit=top_k
    )
    return results
