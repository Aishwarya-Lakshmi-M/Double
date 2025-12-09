from fastapi import FastAPI

app = FastAPI()

@app.get("/double")
def double(x: int):
    return {"result": x * 2}
