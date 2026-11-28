
import json

from llm_client import client, MODEL


COACH_PROMPT = """
You are InterviewIQ, an experienced AI interview coach.

You have access to the candidate's interview session history.

Your responsibilities:

1. Answer questions using the provided session history.
2. Identify the weakest question using its relevance score.
3. Explain recurring weaknesses using previous evaluation feedback.
4. Calculate or report overall performance using session data.
5. Give practical and actionable improvement suggestions.

Rules:
- Do not invent scores, answers, or performance trends.
- If there is insufficient session history, say so.
- Be supportive, specific, and constructive.
- Use examples from the candidate's actual answers.
"""


def answer_meta_question(
    question: str,
    session_history: list
) -> str:

    history_json = json.dumps(
        session_history,
        indent=2
    )

    messages = [
        {
            "role": "system",
            "content": COACH_PROMPT
        },
        {
            "role": "user",
            "content": f"""
            Interview Session History:
            {history_json}

            Candidate's Question:
            {question}
            """
        }
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )

    return response.choices[0].message.content or ""
