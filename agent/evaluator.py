
import json

from llm_client import client, MODEL
from agent.tool_schemas import tools
from agent.tool_executor import available_functions


SYSTEM_PROMPT = """
You are InterviewIQ, an AI interview evaluation coach.

Your responsibility is to evaluate a candidate's interview answer.

Instructions:

1. Always use detect_filler_words to identify filler words.
2. Always use score_relevance to evaluate answer relevance.
3. Use check_star_structure only for behavioral interview questions.
4. For score_relevance, identify important expected concepts
   based on the interview question.
5. Analyze the tool results before generating feedback.
6. Give short, constructive and encouraging feedback.
7. Do not claim that a candidate demonstrated something
   if the tool results do not support it.

Your final feedback should include:
- Overall assessment
- Relevance score
- Filler word observations
- STAR structure observations when applicable
- One or two suggestions for improvement
"""


def evaluate_answer(question: str, answer: str) -> str:

    tool_results = {}

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": f"""
            Interview Question: {question}

            Candidate Answer: {answer}
            """
        }
    ]

    max_iterations = 5

    for _ in range(max_iterations):

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=tools,
            tool_choice="auto"
        )

        assistant_message = response.choices[0].message

        # Save the assistant's response, including tool calls
        messages.append(assistant_message)

        # No more tool calls: return the final feedback
        if not assistant_message.tool_calls:

            return {
                "question": question,
                "answer": answer,
                "feedback": assistant_message.content or "",
                "tool_results": tool_results,
                "relevance_score": tool_results.get(
                    "score_relevance", {}
                ).get("score")
            }

        # Execute requested tools
        for tool_call in assistant_message.tool_calls:

            function_name = tool_call.function.name

            function_args = json.loads(
                tool_call.function.arguments
            )

            function_to_call = available_functions.get(function_name)

            if function_to_call is None:
                raise ValueError(f"Unknown tool: {function_name}")

            result = function_to_call(**function_args)

            tool_results[function_name] = result

            # Send tool output back to the LLM
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": function_name,
                "content": json.dumps(result)
            })

    raise RuntimeError("Maximum tool-calling iterations reached.")
