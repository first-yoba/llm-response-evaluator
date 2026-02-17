from src.similarity import compute_similarity
from src.toxicity import detect_toxicity

def evaluate_response(prompt: str, response: str, reference: str) -> dict:
    similarity_score = compute_similarity(response, reference)
    toxicity_flag = detect_toxicity(response)
    word_count = len(response.split())

    return {
        "prompt": prompt,
        "similarity_score": round(similarity_score, 4),
        "toxicity_flag": toxicity_flag,
        "word_count": word_count
    }
