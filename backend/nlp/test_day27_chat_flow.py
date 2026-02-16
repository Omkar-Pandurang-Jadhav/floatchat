
from backend.nlp.chat_controller import ChatController

chat = ChatController()
session = "user-123"


def send(msg, intent, entities):
    print("\nUSER:", msg)
    result = chat.handle_message(
        session_id=session,
        intent=intent,
        entities=entities
    )
    print("BOT:", result)


# -----------------------------
# CONVERSATION FLOW
# -----------------------------

# 1️⃣ First message
send(
    "Show temperature vs depth",
    intent="graph",
    entities={
        "variables": ["temperature"],
        "min_depth": 0,
        "max_depth": 200
    }
)

# 2️⃣ Follow-up (ambiguous)
send(
    "What about salinity?",
    intent="graph",
    entities={
        "variables": ["salinity"]
    }
)

# 3️⃣ Another follow-up
send(
    "Show it over time",
    intent="graph",
    entities={
        "start_date": "2020-01-01",
        "end_date": "2023-01-01"
    }
)

# 4️⃣ Invalid follow-up
send(
    "Plot oxygen",
    intent="graph",
    entities={
        "variables": ["oxygen"]
    }
)
