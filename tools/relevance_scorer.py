
import re


def score_relevance(
    question: str,
    answer: str,
    expected_keywords: list[str]
) -> dict:
    """
    Evaluate an interview answer based on expected concepts.

    Returns matched and missing keywords with a relevance score.
    """

    if not isinstance(answer, str):
        raise TypeError("Answer must be a string")

    if not isinstance(expected_keywords, list):
        raise TypeError("Expected keywords must be a list")

    if not expected_keywords:
        return {
            "question": question,
            "score": 0,
            "matched_keywords": [],
            "missing_keywords": [],
            "total_keywords": 0
        }

    answer_lower = answer.lower()

    matched_keywords = []
    missing_keywords = []

    for keyword in expected_keywords:
        keyword_lower = keyword.lower().strip()

        # Match the complete word or phrase
        pattern = r"(?<!\w)" + re.escape(keyword_lower) + r"(?!\w)"

        if re.search(pattern, answer_lower):
            matched_keywords.append(keyword)
        else:
            missing_keywords.append(keyword)

    total_keywords = len(expected_keywords)
    score = (len(matched_keywords) / total_keywords) * 100

    return {
        "question": question,
        "score": round(score, 2),
        "matched_keywords": matched_keywords,
        "missing_keywords": missing_keywords,
        "total_keywords": total_keywords
    }
