from app.reader import load_documents
from app.splitter import split_documents
from app.embeddings import (
    create_embeddings,
    create_query_embedding
)
from app.vector_store import (
    create_vector_store,
    save_vector_store,
    load_vector_store
)
from app.retriever import retrieve
from app.generator import generate_answer


class RAGPipeline:

    def __init__(self):

        documents = load_documents("documents")

        self.chunks = split_documents(documents)

        self.index = load_vector_store()

        if self.index is None:

            vectors = create_embeddings(
                self.chunks
            )

            self.index = create_vector_store(
                vectors
            )

            save_vector_store(
                self.index
            )

    def ask(self, question):

        query_embedding = create_query_embedding(
            question
        )

        results = retrieve(
            query_embedding,
            self.index,
            self.chunks,
            k=3
        )

        answer = generate_answer(
            question,
            results
        )

        sources = list({
            result["source"]
            for result in results
        })

        return {
            "answer": answer,
            "sources": sources
        }