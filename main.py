from fastapi import FastAPI

app = FastAPI(title="JARVIS Study Assistant")

@app.get("/")
def home():
    return {"message": "JARVIS Study Assistant is running!"}
