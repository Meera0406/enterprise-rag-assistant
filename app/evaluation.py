from app.rag import RAGPipeline


def run_evaluation():

    rag = RAGPipeline()

    test_cases = [
    {
        "question": "What is FastAPI?",
        "expected_source": "fastapi.txt",
        "should_retrieve": True
    },
    {
        "question": "What is Python?",
        "expected_source": "python.txt",
        "should_retrieve": True
    },
    {
        "question": "What is RAG?",
        "expected_source": "rag.txt",
        "should_retrieve": True
    },
    {
        "question": "What is the capital of Japan?",
        "expected_source": None,
        "should_retrieve": False
    }
]

    passed = 0

    for test in test_cases:

        result = rag.ask(test["question"])

        sources = result["sources"]

        print("\nQuestion:", test["question"])
        print("Retrieved:", sources)

        if test["should_retrieve"]:

            success = test["expected_source"] in sources

        else:

            success = (
                "not contain enough information"
                in result["answer"].lower()
            )

        if success:
            print("Result: PASS")
            passed += 1
        else:
            print("Result: FAIL")

    total = len(test_cases)

    print(f"\nEvaluation Result: {passed}/{total} passed")


if __name__ == "__main__":
    run_evaluation()