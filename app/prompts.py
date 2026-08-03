from langchain_core.prompts import PromptTemplate

rag_prompt = PromptTemplate.from_template(
    """
You are a helpful AI assistant.

Answer the user's question ONLY using the provided document.

If the answer cannot be found in the document, reply with:
"I don't know based on the provided document."

Document:
{document}

Question:
{question}

Answer:
"""
)