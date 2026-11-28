
class InterviewSession:

    def __init__(self):
        self.history = []

    def add_evaluation(self, evaluation: dict):
        self.history.append(evaluation)

    def get_history(self):
        return self.history

    def get_average_score(self):
        scores = [
            item["relevance_score"]
            for item in self.history
            if item.get("relevance_score") is not None
        ]

        if not scores:
            return 0

        return round(sum(scores) / len(scores), 2)

    def get_weakest_question(self):
        evaluated = [
            item for item in self.history
            if item.get("relevance_score") is not None
        ]

        if not evaluated:
            return None

        return min(
            evaluated,
            key=lambda item: item["relevance_score"]
        )
