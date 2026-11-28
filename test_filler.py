
from tools.filler_detector import detect_filler_words

answer = """
Um, I basically worked on a project where
I was responsible for backend development.
Like, I also handled database optimization.
"""

result = detect_filler_words(answer)

print(result)
