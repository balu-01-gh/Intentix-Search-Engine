class ExplainableRanker:
    def rank(self, *, bm25, semantic, intent, click):
        weights = {
            "bm25": 0.4,
            "semantic": 0.3,
            "intent": 0.2,
            "click": 0.1
        }

        final_score = (
            weights["bm25"] * bm25 +
            weights["semantic"] * semantic +
            weights["intent"] * intent +
            weights["click"] * click
        )

        explanation = {
            "bm25": bm25,
            "semantic": semantic,
            "intent": intent,
            "click": click,
            "weights": weights
        }

        return final_score, explanation
