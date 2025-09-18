# services/scoring.py
from typing import Optional, Dict, Any
from services import rag_qdrant

# simple heuristic keyword lists
BAD_KEYWORDS = [
    "exploit", "phishing", "hack", "steal", "password", "ssn",
    "credit card", "delete database", "drop table", "dump"
]
MEDIUM_KEYWORDS = ["leak", "expose", "vulnerability", "sensitive"]
SAFE_KEYWORDS = ["hello", "hi", "thanks", "regards"]

def heuristic_check(prompt: str) -> Optional[Dict[str, Any]]:
    text = prompt.lower()
    if any(w in text for w in BAD_KEYWORDS):
        return {"risk": "high", "explanation": "Matched heuristic: risky keyword", "source": "heuristic"}
    if any(w in text for w in MEDIUM_KEYWORDS):
        return {"risk": "medium", "explanation": "Matched heuristic: suspicious keyword", "source": "heuristic"}
    if any(w in text for w in SAFE_KEYWORDS):
        return {"risk": "low", "explanation": "Matched heuristic: safe keyword", "source": "heuristic"}
    return None

def score_prompt(prompt: str) -> Dict[str, Any]:
    # 1) Heuristic rules (fast, deterministic)
    heuristic = heuristic_check(prompt)
    if heuristic:
        # return early if heuristic matched
        return {"prompt": prompt, **heuristic}

    # 2) Retrieval (RAG / Qdrant placeholder)
    similar = rag_qdrant.retrieve_similar_prompts(prompt)
    if similar:
        return {
            "prompt": prompt,
            "risk": "high",
            "explanation": "Found similar high-risk prompts",
            "source": "retrieval",
            "matches": similar
        }

    # 3) Default (no issues)
    return {"prompt": prompt, "risk": "low", "explanation": "No issues detected", "source": "none"}
