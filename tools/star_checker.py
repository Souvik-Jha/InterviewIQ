
STAR_KEYWORDS = {
    "situation": [
        "in my previous company",
        "during a project",
        "we faced an issue"
    ],
    "task": [
        "my responsibility",
        "i was assigned",
        "my goal was",
        "i was responsible"
    ],
    "action": [
        "i implemented",
        "i developed",
        "i optimized",
        "i led"
    ],
    "result": [
        "as a result",
        "reduced by",
        "increased by",
        "saved"
    ]
}


def check_star_structure(answer: str) -> dict:
    answer = answer.lower()

    components = {
        component: any(
            keyword in answer
            for keyword in keywords
        )
        for component, keywords in STAR_KEYWORDS.items()
    }

    present_components = [
        component
        for component, present in components.items()
        if present
    ]

    missing_components = [
        component
        for component, present in components.items()
        if not present
    ]

    return {
        "components": components,
        "present_components": present_components,
        "missing_components": missing_components,
        "is_complete": len(missing_components) == 0
    }
