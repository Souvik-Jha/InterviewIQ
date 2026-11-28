
from tools.relevance_scorer import score_relevance


question = "Explain the JavaScript Event Loop."

expected_keywords = [
    "call stack",
    "event loop",
    "callback queue",
    "microtask queue",
    "non-blocking"
]

answer = """
JavaScript uses a call stack to execute code.
The event loop handles asynchronous operations.
It processes callbacks from queues and enables
non-blocking execution.
"""

result = score_relevance(question,answer,expected_keywords)

print(result)
