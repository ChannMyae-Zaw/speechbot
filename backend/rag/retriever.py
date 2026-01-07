from rag.loader import load_documents
from rag.chunker import chunk_text
from rag.embedder import embed_texts
from rag.vector_store import VectorStore

class RAGRetriever:
    def __init__(self, kb_path: str):
        docs = load_documents(kb_path)
        chunks = []
        for doc in docs:
            chunks.extend(chunk_text(doc))

        embeddings = embed_texts(chunks)
        self.store = VectorStore(embeddings, chunks)

    def retrieve(self, query: str, top_k=1) -> str:
        query_embedding = embed_texts([query])[0]
        results = self.store.search(query_embedding, top_k)
        return "\n".join(results)
