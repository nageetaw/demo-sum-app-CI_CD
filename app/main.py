from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Sum API")

class SumRequest(BaseModel):
    a: float
    b: float

class SumResponse(BaseModel):
    result: float

@app.post("/sum", response_model=SumResponse)
def compute_sum(payload: SumRequest):
    """Return the sum of two numbers."""
    res = payload.a + payload.b
    return SumResponse(result=res)

@app.get("/health")
def health():
    return {"status": "ok"}
