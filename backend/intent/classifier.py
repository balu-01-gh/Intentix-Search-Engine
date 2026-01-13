import re

INTENT_RULES = {
    "learn": [r"\blearn\b", r"\broadmap\b", r"\bbeginner\b", r"\btutorial\b"],
    "compare": [r"\bvs\b", r"\bcompare\b", r"\bdifference\b"],
    "howto": [r"\bhow to\b", r"\bsteps\b", r"\bbuild\b"],
    "definition": [r"\bwhat is\b", r"\bdefine\b", r"\bmeaning\b"],
    "troubleshoot": [r"\berror\b", r"\bissue\b", r"\bfix\b", r"\bnot working\b"]
}

class IntentClassifier:
    def classify(self, query: str) -> str:
        q = query.lower()
        for intent, patterns in INTENT_RULES.items():
            for p in patterns:
                if re.search(p, q):
                    return intent
        return "general"
