import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

EMBED_MODEL = "all-MiniLM-L6-v2"
DATA_PATHS = ["data/ooh_sample.txt", "data/state_standards.txt", "data/iep_samples.txt"]

class FAISSRAGPipeline:
    def __init__(self):
        self.embedder = SentenceTransformer(EMBED_MODEL)
        self.documents, self.embeddings = self.ingest_documents()
        self.index = faiss.IndexFlatL2(self.embeddings.shape[1])
        self.index.add(self.embeddings)

    def ingest_documents(self):
        docs = []
        for fname in DATA_PATHS:
            with open(fname, "r", encoding="utf-8") as f:
                text = f.read()
                chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]
                docs += chunks
        embeddings = self.embedder.encode(docs, convert_to_numpy=True)
        return docs, embeddings

    def retrieve(self, query, k=5):
        q_emb = self.embedder.encode([query], convert_to_numpy=True)
        D, I = self.index.search(q_emb, k)
        return [self.documents[i] for i in I[0]]
