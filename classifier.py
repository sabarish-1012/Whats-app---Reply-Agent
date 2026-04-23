# classifier.py - Intent detection without AI (fast + free)

INTENT_RULES = {
    "pricing": ["price", "cost", "how much", "rate", "fee", "charge", "plan", "rupee", "inr"],
    "hours": ["timing", "open", "close", "hours", "when", "available", "time"],
    "delivery": ["delivery", "ship", "track", "order", "arrive", "dispatch"],
    "refund": ["refund", "return", "cancel", "money back", "exchange"],
    "greeting": ["hi", "hello", "hey", "good morning", "good evening", "namaste"],
}

def classify_intent(message: str) -> str:
    message_lower = message.lower()
    for intent, keywords in INTENT_RULES.items():
        if any(kw in message_lower for kw in keywords):
            return intent
    return "general"