from typing import Union
from contextlib import asynccontextmanager
from fastapi import FastAPI
from llama_cpp import Llama
from .routes import chat

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.model = Llama(model_path="./llms/codellama-7b-instruct.Q4_K_M.gguf", chat_format="llama2")
    yield
    
app = FastAPI(lifespan=lifespan)

@app.get("/")
def read_root():
    return "OK"

app.include_router(chat.router, prefix="/api", tags="chat")