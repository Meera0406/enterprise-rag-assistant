from app.reader import load_documents
from app.splitter import split_documents
from app.embeddings import (
    create_embeddings,
    create_query_embedding
)
from app.vector_store import create_vector_store
from app.retriever import retrieve
from app.generator import generate_answer


documents = load_documents("documents")

chunks = split_documents(documents)

vectors = create_embeddings(chunks)

index = create_vector_store(vectors)

print("Number of chunks:", len(chunks))
print("Number of vectors:", len(vectors))
print("Vector dimensions:", len(vectors[0]))


question = input("\nAsk a question: ")

query_embedding = create_query_embedding(question)

results = retrieve(
    query_embedding,
    index,
    chunks,
    k=3
)

answer = generate_answer(
    question,
    results
)

print("\nAnswer:")
print(answer)

print("\nSources:")

for result in results:

    print("-", result["source"])