from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams
from sentence_transformers import SentenceTransformer
import os

class QdrantClientWrapper:
    def __init__(self):
        try:
            # try connect to local qdrant
            self.client = QdrantClient(url=os.getenv('QDRANT_URL','http://127.0.0.1:6333'))
            self.model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
            self.collection_name = 'math_kb'
            # try create collection if not exists
            try:
                self.client.get_collection(self.collection_name)
            except Exception:
                self.client.recreate_collection(self.collection_name, vectors_config=VectorParams(size=384, distance='Cosine'))
        except Exception as e:
            print('Qdrant connection failed:', e)
            self.client = None

    def upsert_documents(self, docs):
        # docs: list of {'id': str, 'question':str, 'answer':str, 'steps':list}
        if not self.client:
            return False
        texts = [d['question'] for d in docs]
        embeddings = self.model.encode(texts).tolist()
        points = []
        for d, emb in zip(docs, embeddings):
            points.append({'id': d['id'], 'vector': emb, 'payload': {'question': d['question'], 'answer': d['answer'], 'steps': d.get('steps',[])}})
        self.client.upsert(collection_name=self.collection_name, points=points)
        return True

    def search(self, query, top_k=3):
        if not self.client:
            return []
        emb = self.model.encode([query])[0].tolist()
        hits = self.client.search(collection_name=self.collection_name, query_vector=emb, limit=top_k)
        # normalize return
        results = []
        for h in hits:
            results.append({'id': h.id, 'score': h.score, 'payload': h.payload})
        return results
