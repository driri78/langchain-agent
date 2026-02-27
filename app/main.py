from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home(text: str):
    return {"message" : text}