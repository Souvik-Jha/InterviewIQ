
from agent.evaluator import evaluate_answer
from agent.session import InterviewSession
from agent.coach import answer_meta_question


# Create one interview session
session = InterviewSession()


def submit_answer(question, answer):

    evaluation = evaluate_answer(question, answer)

    # Save the complete evaluation
    session.add_evaluation(evaluation)

    print("\nINTERVIEW FEEDBACK")
    print("------------------")
    print(evaluation["feedback"])

    print("\nSESSION HISTORY")
    print(session.get_history())

    print("\nAVERAGE SCORE:")
    print(session.get_average_score())

    print("\nWEAKEST QUESTION:")
    print(session.get_weakest_question())


# Question 1
submit_answer(
    "How did you improve API performance?",
    """
    In my previous company, our APIs were slow.
    My responsibility was to improve performance.
    I implemented Redis caching.
    As a result, response time decreased by 40%.
    """
)

# Question 2
submit_answer(
    "Explain the JavaScript event loop.",
    """
    JavaScript uses a call stack and event loop
    to handle asynchronous operations. Promises
    use the microtask queue.
    """
)

# Question 3
submit_answer(
    "What is database indexing?",
    """
    Database indexing improves query performance
    and makes data retrieval faster.
    """
)


print("\nASK THE INTERVIEW COACH")

meta_question = """
Which question did I perform worst on,
and what should I improve?
"""

coach_response = answer_meta_question(
    meta_question,
    session.get_history()
)

print(coach_response)
