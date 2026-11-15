from fastapi import FastAPI

app = FastAPI(title="AI全栈学习后端")

@app.get("/")
def hello():
    return {"message": "Hello AI Fullstack", "status": "ok"}
