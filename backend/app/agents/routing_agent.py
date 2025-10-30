from pathlib import Path
import json
from .local_solver import LocalSolver
from db.qdrant_client import QdrantClientWrapper
from .web_search import MockWebSearch

KB_PATH = Path(__file__).resolve().parents[2] / 'data' / 'knowledge_base.json'

class RoutingAgent:
    def __init__(self):
        # Load local KB JSON as fallback seed
        if KB_PATH.exists():
            with open(KB_PATH, 'r', encoding='utf-8') as f:
                self.kb = json.load(f)
        else:
            self.kb = []
        # Connect to Qdrant (if running)
        self.qdrant = QdrantClientWrapper()
        self.solver = LocalSolver()
        self.web = MockWebSearch()
        # similarity threshold for vector match (0-1)
        self.sim_threshold = 0.78

    def route(self, question: str, level: str = "medium"):
        q = question.strip()
        # 1) Try Vector KB (Qdrant) first
        try:
            hits = self.qdrant.search(q, top_k=3)
            if hits:
                best = hits[0]
                if best.get('score', 0) >= self.sim_threshold:
                    return {
                        "final_answer": best.get('payload', {}).get('answer'),
                        "steps": best.get('payload', {}).get('steps'),
                        "source": "VectorKB",
                        "confidence": float(best.get('score'))
                    }
        except Exception:
            # Qdrant not running or error — fallback to file-based KB
            pass

        # 2) Try file-based KB (seed)
        for item in self.kb:
            if item.get('question').strip().lower() == q.lower() or q.lower() in item.get('question','').lower():
                return {
                    "final_answer": item.get('answer'),
                    "steps": item.get('steps'),
                    "source": "KnowledgeBase",
                    "confidence": 0.95
                }

        # 3) Try local solver (SymPy)
        solved = self.solver.try_solve(q)
        if solved:
            return {
                "final_answer": solved.get('answer'),
                "steps": solved.get('steps'),
                "source": "LocalSolver",
                "confidence": 0.9
            }

        # 4) MCP/Web extraction (mock) — if still not found
        web = self.web.search_and_extract(q)
        if web:
            return {
                "final_answer": web.get('answer'),
                "steps": web.get('steps'),
                "source": "Web(MOCK)",
                "confidence": 0.6,
                "provenance": web.get('source')
            }

        # 5) Nothing found
        return {
            "error": "No reliable match found. The full implementation would call an MCP-enabled web extractor.",
            "source": "NONE",
            "confidence": 0.0
        }
