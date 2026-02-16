from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from backend.nlp.chat_controller import ChatController
from backend.nlp.intent_classifier import IntentClassifier
from backend.nlp.entity_extractor import EntityExtractor

router = APIRouter(prefix="/chat", tags=["Chat"])

chat_controller = ChatController()
intent_classifier = IntentClassifier()
entity_extractor = EntityExtractor()


# -----------------------------
# Request / Response models
# -----------------------------
class ChatRequest(BaseModel):
    session_id: str
    message: str


class ChatResponse(BaseModel):
    type: str
    payload: dict | None = None
    message: str | None = None


# -----------------------------
# Chat endpoint
# -----------------------------
@router.post("/")
def chat_endpoint(req: ChatRequest):
    """
    End-to-end chat pipeline:
    message → intent → entities → memory → planner
    """

    try:
        intent = intent_classifier.classify(req.message)
        entities = entity_extractor.extract(req.message)

        result = chat_controller.handle_message(
            session_id=req.session_id,
            intent=intent,
            entities=entities
        )

        # -----------------------------
        # GRAPH
        # -----------------------------
        if isinstance(result, dict) and result.get("type") == "graph":
            return ChatResponse(
                type="graph",
                payload=result.get("payload")
            )

        # -----------------------------
        # MAP
        # -----------------------------
        if isinstance(result, dict) and result.get("type") == "map":
            return ChatResponse(
                type="map",
                payload=result.get("payload")
            )

        # -----------------------------
        # ✅ STATS (MISSING BEFORE)
        # -----------------------------
        if isinstance(result, dict) and result.get("type") == "stats":
            return ChatResponse(
                type="stats",
                payload=result
            )

        # -----------------------------
        # TEXT FALLBACK
        # -----------------------------
        return ChatResponse(
            type="text",
            message=result.get("message", "I couldn't understand your request.")
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Chat processing failed: {e}"
        )
