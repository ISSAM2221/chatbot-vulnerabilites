from fastapi import FastAPI
from pydantic import BaseModel, Field

from generation import repondre

app = FastAPI(title="API du chatbot vulnérabilités")


class Demande(BaseModel):
    question: str = Field(min_length=1, max_length=500)


@app.post("/chat")
def chat(demande: Demande):
    reponse, sources = repondre(demande.question)
    return {"reponse": reponse, "sources": sources}