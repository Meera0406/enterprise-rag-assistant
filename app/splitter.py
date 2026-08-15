from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )

    chunks = []

    for document in documents:

        split_texts = splitter.split_text(document["text"])

        for text in split_texts:

            chunks.append({
                "text": text,
                "source": document["source"]
            })

    return chunks