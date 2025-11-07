from fastapi import FastAPI
from fastapi_mcp import FastApiMCP

app = FastAPI(title ="Calculator API")

@app.post("/multiply")
def multiply_numbers(a:float, b:float):
    """
    multiply two numbers and returns the result
    """
    result =a*b
    return{"result":result}
@app.post("/add")
def multiply_numbers(a:float, b:float):
    """
    add two numbers and returns the result
    """
    result =a+b
    return{"result":result}
@app.post("/subtract")
def subtract_numbers(a: float, b: float):
    """
    Subtracts two numbers and returns the result.
    """
    result = a - b
    return {"result": result}
#Converting it to MCP
mcp = FastApiMCP(app, name="Calculator MCP")
mcp.mount_http()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8002)