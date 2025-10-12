from typing import List
from llama_cpp import Llama
from ..models.chat import Message, ChatRequest

def generate_response(model: Llama = None, chat_request: ChatRequest = None):
    messages = chat_request.messages
    user_message = messages[-1].content if messages else ""
    response = model(user_message, temperature=chat_request.temperature, max_tokens=chat_request.max_tokens)
    return response