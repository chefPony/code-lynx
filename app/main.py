from typing import Union
from contextlib import asynccontextmanager
from fastapi import FastAPI
from llama_cpp import Llama
from .routes import chat

models = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
#    models["StarCoder2-3B"] = Llama(model_path="./models/starcoder2-3b-Q5_K_S.gguf")
#    yield
#    models.clear()
    foo = 1
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/")
def read_root():
    return "OK"

app.include_router(chat.router, prefix="/api", tags="chat")