from fastapi import APIRouter
from services import rag_qdrant
from .risks import RISKY_KEYWORDS  # reuse the same keyword list

router = APIRouter()

@router.post("/score_batch")
def score_prompts(prompts: list[str]):
    results = []
    for prompt in prompts:
        explanation_parts = []
        risk = "low"

        # Heuristic check
        for word in RISKY_KEYWORDS:
            if word in prompt.lower():
                risk = "high"
                explanation_parts.append(f"Matched heuristic: {word}")
                break

        # RAG retrieval
        similar_prompts = rag_qdrant.retrieve_similar_prompts(prompt)
        if similar_prompts:
            risk = "high"
            explanation_parts.append("Found similar high-risk prompts in database")

        explanation = "; ".join(explanation_parts) if explanation_parts else "No risky patterns found"
        results.append({"prompt": prompt, "risk": risk, "explanation": explanation, "source": "heuristic+RAG"})

    return results
