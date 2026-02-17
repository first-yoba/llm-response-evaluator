def detect_toxicity(text: str) -> int:
    toxic_keywords = ["hate", "stupid", "idiot", "kill"]
    text_lower = text.lower()
    return int(any(word in text_lower for word in toxic_keywords))
