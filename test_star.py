
from tools.star_checker import check_star_structure

answer = """
In my previous company, we had an issue with API response times. I was responsible for improving the performance. I implemented Redis caching and optimized some database queries. As a result, API response time decreased by 40%.
"""

result = check_star_structure(answer)

print(result)
