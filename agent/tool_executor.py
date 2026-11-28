
from tools.filler_detector import detect_filler_words
from tools.star_checker import check_star_structure
from tools.relevance_scorer import score_relevance


available_functions = {
    "detect_filler_words": detect_filler_words,
    "check_star_structure": check_star_structure,
    "score_relevance": score_relevance
}
