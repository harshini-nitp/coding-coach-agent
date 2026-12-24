from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from agent import ask_coach

app = FastAPI(
    title="Agentic Coding Coach API",
    description="Evaluates candidate code using sandboxed execution, FAISS RAG notes, and LangGraph tool calling.",
    version="1.0.0",
)

# Request schema: validates incoming JSON from clients
class EvaluationRequest(BaseModel):
    problem_statement: str = Field(..., example="Find the max length subarray with sum <= k.")
    code: str = Field(..., example="def max_len_subarray(nums, k):\n    ...")

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/evaluate")
def evaluate_submission(req: EvaluationRequest):
    try:
        prompt = f"Problem: {req.problem_statement}\n\nCandidate Code:\n{req.code}"
        return ask_coach(prompt)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
