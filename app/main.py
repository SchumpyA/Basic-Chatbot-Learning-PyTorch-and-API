from fastapi import FastAPI
from pydantic import BaseModel
from app.model import get_response

# To run code run the command: uvicorn app.main:app --reload, copy the given http link and add /docs to the end of it

app = FastAPI()

class Message(BaseModel):
    text: str

@app.post("/chat")
def chat(msg: Message):
    reply = get_response(msg.text)
    return {"response": reply}