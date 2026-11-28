import re

FILLER_WORDS = ["um", "like", "basically"]

def detect_filler_words(answer: str) -> dict:

    if not isinstance(answer, str):
        raise TypeError("Answer must be a string")

    if not answer.strip():
        return {
            "filler_words": [],
            "total_count": 0
        }

    pattern = r"\b(?:" + "|".join(FILLER_WORDS) + r")\b"

    matches = re.findall(pattern, answer, flags=re.IGNORECASE)

    return {
        "filler_words": matches,
        "total_count": len(matches)
    }

