from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from FastAPI on AWS-style setup"}

@app.get("/about")
def about():
    return {"message": "This is so exhausting but we are getting there!"}