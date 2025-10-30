from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agents.routing_agent import RoutingAgent
from guardrails.input_guard import validate_input

app = FastAPI(title="Math Routing Agent - Demo v3")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

agent = RoutingAgent()

class Query(BaseModel):
    question: str
    level: str = "medium"

@app.get("/")
async def home():
    return {"message":"Math Routing Agent v3 — POST /ask to query."}

@app.post("/ask")
async def ask(query: Query):
    valid, reason = validate_input(query.question)
    if not valid:
        raise HTTPException(status_code=400, detail=reason)
    response = agent.route(query.question, level=query.level)
    return response

@app.post("/feedback")
async def feedback(payload: dict):
    from api.feedback import store_feedback
    store_feedback(payload)
    return {"status":"ok"}
