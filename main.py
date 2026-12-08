
from fastapi import FastAPI

app = FastAPI(
    title="My Backend API",
    description="My first deployed backend application",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "My API is running successfully",
        "status": "online"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id,
        "username": "developer"
    }
