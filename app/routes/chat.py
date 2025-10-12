from fastapi import APIRouter
from ..models.chat import ChatRequest, ChatResponse
from ..services.inference import generate_response

router = APIRouter()


@router.post("/chat")
async def chat(request: ChatRequest) -> ChatResponse:
    content = generate_response(messages=request.messages)
    return ChatResponse(response=content)