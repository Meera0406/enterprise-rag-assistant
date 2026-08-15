import os


def load_documents(directory):

    documents = []

    for filename in os.listdir(directory):

        file_path = os.path.join(directory, filename)

        if os.path.isfile(file_path):

            with open(file_path, "r", encoding="utf-8") as file:

                documents.append({
                    "text": file.read(),
                    "source": filename
                })

    return documents