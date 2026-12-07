from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home() -> dict:
    return {"service": "lab4 demo", "status": "ok"}


@app.get("/posts/1")
def post() -> dict:
    return {"id": 1, "title": "test", "body": "soak test target", "userId": 1}
