from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Operation(BaseModel):
    num1: float
    num2: float

@app.post("/add/")
async def add(operation: Operation):
    return {"result": operation.num1 + operation.num2}

@app.post("/subtract/")
async def subtract(operation: Operation):
    return {"result": operation.num1 - operation.num2}

@app.post("/multiply/")
async def multiply(operation: Operation):
    return {"result": operation.num1 * operation.num2}

@app.post("/divide/")
async def divide(operation: Operation):
    if operation.num2 == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    else:
        return {"result": operation.num1 / operation.num2}

