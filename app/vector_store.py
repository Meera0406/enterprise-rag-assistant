import faiss
import numpy as np
from pathlib import Path


INDEX_PATH = Path("faiss.index")


def create_vector_store(embeddings):

    vectors = np.array(embeddings).astype("float32")

    dimension = vectors.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(vectors)

    return index


def save_vector_store(index):

    faiss.write_index(
        index,
        str(INDEX_PATH)
    )


def load_vector_store():

    if not INDEX_PATH.exists():
        return None

    return faiss.read_index(
        str(INDEX_PATH)
    )