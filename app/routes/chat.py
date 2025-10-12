from fastapi import APIRouter, Request
from ..models.chat import ChatRequest, ChatResponse
from ..services.inference import generate_response

router = APIRouter()


@router.post("/chat")
async def chat(request: Request, chat: ChatRequest):
    model = request.app.state.model
    content = generate_response(model=model, chat_request=chat)
    return content