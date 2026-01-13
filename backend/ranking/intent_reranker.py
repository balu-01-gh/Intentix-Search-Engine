INTENT_BOOSTS = {
    "learn": ["basics", "introduction", "overview", "tutorial"],
    "compare": ["vs", "comparison", "difference"],
    "howto": ["how", "guide", "steps"],
    "definition": ["what is", "definition", "basics"],
    "troubleshoot": ["error", "fix", "issue"]
}

def apply_intent_boost(intent: str, results: list[dict], boost: float = 0.15):
    keywords = INTENT_BOOSTS.get(intent, [])

    for r in results:
        title = r["title"].lower()
        if any(k in title for k in keywords):
            r["score"] = round(r["score"] * (1 + boost), 4)

    return results
