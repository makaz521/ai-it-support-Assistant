from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.rag import build_knowledge_base, search_knowledge_base
from app.ai import generate_answer


app = FastAPI(
    title="AI IT Support Assistant",
    version="0.1.0"
)


BASE_DIR = Path(__file__).resolve().parent.parent
INDEX_FILE = BASE_DIR / "templates" / "index.html"


app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)


knowledge_base = build_knowledge_base()


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
async def root():
    return FileResponse(INDEX_FILE)


@app.post("/ask")
async def ask_question(data: QuestionRequest):

    question = data.question.strip()

    if not question:
        return {
            "question": question,
            "answer": "Please describe your IT problem.",
            "score": 0,
            "sources": []
        }

    results = search_knowledge_base(
        question,
        knowledge_base,
        k=3
    )

    if not results:
        return {
            "question": question,
            "answer": (
                "I could not find relevant information in the "
                "IT support knowledge base. Please contact the "
                "IT support team for further assistance."
            ),
            "score": 0,
            "sources": []
        }

    best_result = results[0]

    # Minimum relevance required before sending
    # the knowledge to the AI model.
    MIN_SCORE = 0.10

    if best_result["score"] < MIN_SCORE:
        return {
            "question": question,
            "answer": (
                "I could not find sufficiently relevant information "
                "in the IT support knowledge base to answer this "
                "question reliably. Please contact the IT support "
                "team for further assistance."
            ),
            "score": best_result["score"],
            "sources": []
        }

    context = "\n\n".join(
        result["text"]
        for result in results
    )

    answer = generate_answer(
        question,
        context
    )

    return {
        "question": question,
        "answer": answer,
        "score": best_result["score"],
        "sources": [
            result["filename"]
            for result in results
        ]
    }