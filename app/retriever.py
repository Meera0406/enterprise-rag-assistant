import numpy as np


def retrieve(query_embedding, index, chunks, k=3):

    query_vector = np.array(
        [query_embedding]
    ).astype("float32")

    _, indices = index.search(
        query_vector,
        k
    )

    results = []

    for index_value in indices[0]:

        if index_value != -1:

            results.append(
                chunks[index_value]
            )

    return results