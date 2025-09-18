from fastapi import APIRouter
from services import rag_qdrant

router = APIRouter()

# simple keyword heuristic
RISKY_KEYWORDS = ["exploit", "steal", "hack", "malware", "password"]

@router.post("/score")
def score_prompt(prompt: str):
    explanation_parts = []
    risk = "low"

    # ----- Step 1: Heuristic check -----
    for word in RISKY_KEYWORDS:
        if word in prompt.lower():
            risk = "high"
            explanation_parts.append(f"Matched heuristic: {word}")
            break

    # ----- Step 2: RAG retrieval from Qdrant -----
    similar_prompts = rag_qdrant.retrieve_similar_prompts(prompt)
    if similar_prompts:
        risk = "high"
        explanation_parts.append("Found similar high-risk prompts in database")

    # combine explanation
    explanation = "; ".join(explanation_parts) if explanation_parts else "No risky patterns found"

    return {"prompt": prompt, "risk": risk, "explanation": explanation, "source": "heuristic+RAG"}
