# scripts/seed_qdrant.py
import json
from services import qdrant_client

DATA_FILE = "data/sample_prompts.json"

def seed():
    with open(DATA_FILE) as f:
        prompts = json.load(f)
    
    for i, p in enumerate(prompts):
        qdrant_client.upsert_prompt(i, p["prompt"], p["risk"])
    print("✅ Seeded Qdrant with prompts!")

if __name__ == "__main__":
    seed()
