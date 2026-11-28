
tools = [
    {
        "type": "function",
        "function": {
            "name": "detect_filler_words",
            "description": (
                "Detect filler words such as um, like, and basically "
                "in the candidate's interview answer. "
                "Use this to evaluate speaking clarity."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "answer": {
                        "type": "string",
                        "description": "The candidate's complete answer."
                    }
                },
                "required": ["answer"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "check_star_structure",
            "description": (
                "Check whether a behavioral interview answer contains "
                "Situation, Task, Action, and Result components. "
                "Use this for behavioral questions."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "answer": {
                        "type": "string",
                        "description": "The candidate's complete answer."
                    }
                },
                "required": ["answer"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "score_relevance",
            "description": (
                "Calculate how many expected concepts are covered "
                "in the candidate's answer. Use this to evaluate "
                "relevance to the interview question."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {
                        "type": "string",
                        "description": "The interview question."
                    },
                    "answer": {
                        "type": "string",
                        "description": "The candidate's complete answer."
                    },
                    "expected_keywords": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": (
                            "Important concepts expected in a good answer."
                        )
                    }
                },
                "required": [
                    "question",
                    "answer",
                    "expected_keywords"
                ]
            }
        }
    }
]
