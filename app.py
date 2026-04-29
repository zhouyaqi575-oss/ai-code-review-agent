from fastapi import FastAPI
from pydantic import BaseModel
from agents.coordinator import Coordinator

app = FastAPI()

coordinator = Coordinator()


class CodeRequest(BaseModel):
    code: str


@app.post("/review")
def review_code(req: CodeRequest):
    result = coordinator.run(req.code)

    return {
        "status": "success",
        "data": result
    }
