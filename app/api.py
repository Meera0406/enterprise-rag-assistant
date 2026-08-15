from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.rag import RAGPipeline
import logging

from app.logging_config import setup_logging

setup_logging()

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Enterprise RAG Assistant",
    version="1.0.0"
)


rag = RAGPipeline()


class QuestionRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=1000
    )


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):
    logger.info(
        "Received question: %s",
        request.question
    )
    try:

        result = rag.ask(request.question)

        logger.info(
            "Question processed successfully"
        )

        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except Exception as error:

        logger.exception(
            "Failed to process question"
        )

        raise HTTPException(
            status_code=500,
            detail="Failed to process the question"
        ) from error