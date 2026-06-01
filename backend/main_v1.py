from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def health_check():
    return {"status": "backend is running"}


@app.post("/ask")
def ask_question(data: QuestionRequest):
    question = data.question

    fake_ai_answer = (
        f"Tu as demandé : '{question}'. "
        "Voici une réponse simulée par l'IA. "
        "Dans une vraie version, cette partie appellerait un modèle LLM."
    )

    return {
        "question": question,
        "answer": fake_ai_answer
    }