from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Task Tracker API"}

@app.get("/tasks")
def get_tasks():
    return {"message": "All tasks"}