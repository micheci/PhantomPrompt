import json
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "sample_prompts.json"

def retrieve_similar_prompts(prompt: str):
    # Temporary: load sample prompts and return all high-risk ones
    with open(DATA_FILE) as f:
        prompts = json.load(f)
    
    # In real RAG: compute embeddings and find nearest neighbors
    return [p for p in prompts if p["risk"] == "high" and p["prompt"].lower() in prompt.lower()]
