from typing import List
from llama_cpp import Llama
from ..models.chat import Message

def generate_response(model: Llama = None, messages: List[Message] = []):
    user_message = messages[-1].content if messages else ""
    return f"Echo: {user_message}"