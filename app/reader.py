from pathlib import Path


def load_document(file_path):
    path = Path(file_path)

    with path.open("r", encoding="utf-8") as file:
        return file.read()