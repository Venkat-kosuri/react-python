import os
from chromadb.config import Settings
import chromadb


CHROMA_PATH = os.getenv('VECTOR_DB_PATH', './backend/data/vectordb')


class VectorStore:
    def __init__(self):
        # Local persistent Chroma client (DuckDB + Parquet)
        self.client = chromadb.Client(Settings(chroma_db_impl="duckdb+parquet", persist_directory=CHROMA_PATH))
        self.collection = None
        self._ensure_collection()

    def _ensure_collection(self):
        existing = [c.name for c in self.client.list_collections()]
        if 'clinic_faqs' in existing:
            self.collection = self.client.get_collection('clinic_faqs')
        else:
            self.collection = self.client.create_collection(name='clinic_faqs')

    def upsert(self, ids, metadatas, documents, embeddings=None):
        self.collection.add(ids=ids, metadatas=metadatas, documents=documents, embeddings=embeddings)
        self.client.persist()

    def query(self, query_embeddings, n_results=3):
        # Query by embedding; include IDs and distances for transparency
        return self.collection.query(query_embeddings=query_embeddings, n_results=n_results, include=['metadatas','documents','distances','ids'])

