# Math Routing Agent — Demo v3

Upgraded demo scaffold v3 with:
- FastAPI backend with SymPy local solver
- Qdrant integration wrapper (docker-compose provided) for Vector KB
- Mock MCP/WebSearch pipeline (simulates Tavily/Serper) so demo works offline
- Routing: KB (Qdrant) -> LocalSolver -> MCP/WebSearch fallback (mock)
- Feedback endpoint and storage
- Frontend static UI to query backend and submit feedback

## Run steps (Windows PowerShell / Linux)
1. Extract this repo.
2. Backend:
   cd math-routing-agent-demo-v3/backend
   python -m venv venv
   # Activate venv:
   # Windows: .\venv\Scripts\activate
   # macOS/Linux: source venv/bin/activate
   pip install -r requirements.txt

   # Optional: start Qdrant (if you want real vector DB)
   # docker-compose up -d
   # Wait until Qdrant starts (localhost:6333)

   # Start backend:
   cd app
   uvicorn main:app --reload --port 8000

3. Frontend:
   cd frontend
   python -m http.server 5500
   Open http://localhost:5500

## Notes
- The MCP/web_search module is mocked to return canned web-extraction results when the KB and local solver fail.
- To use a real web search, implement `backend/app/agents/mcp_client.py` to call Tavily/Serper APIs and adjust `web_search.py`.
- Qdrant integration is provided via `qdrant_client.py` but requires Qdrant server to be running (see docker-compose).
