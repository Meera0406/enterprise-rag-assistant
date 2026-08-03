from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

from app.config import GEMINI_API_KEY, MODEL_NAME
from app.prompts import rag_prompt

llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    google_api_key=GEMINI_API_KEY,
)

parser = StrOutputParser()

chain = rag_prompt | llm | parser


def ask_document(document, question):
    return chain.invoke(
        {
            "document": document,
            "question": question,
        }
    )