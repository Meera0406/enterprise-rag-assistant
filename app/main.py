from app.rag import ask_document
from app.reader import load_document


def main():
    document = load_document("documents/sample.txt")

    question = input("Ask a question: ")

    answer = ask_document(document, question)

    print("\nAnswer:\n")
    print(answer)


if __name__ == "__main__":
    main()