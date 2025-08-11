import faiss
import numpy as np

class VectorStore:
    def __init__(self, dim):
        self.index = faiss.IndexFlatL2(dim)
        self.logs = []

    def add_log(self, embedding, log):
        self.index.add(np.array([embedding]).astype('float32'))
        self.logs.append(log)

    def search(self, query_embedding, k=3):
        D, I = self.index.search(np.array([query_embedding]).astype('float32'), k)
        results = [self.logs[i] for i in I[0]]
        return results