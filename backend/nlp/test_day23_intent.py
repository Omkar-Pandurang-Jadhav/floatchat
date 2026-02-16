from backend.nlp.intent_classifier import IntentClassifier
from backend.nlp.intent_router import IntentRouter

queries = [
    "Show temperature vs depth",
    "Plot temperature over time",
    "Where is float moving?"
]

for q in queries:
    print("=" * 60)
    print("Query:", q)

    intent = IntentClassifier.classify(q)
    print("Detected Intent:", intent)

    result = IntentRouter.handle(intent, q)
    print("Result:", result)
