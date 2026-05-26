from fastapi import FastAPI
import socket

app = FastAPI()

hostname = socket.gethostname()


@app.get("/")
def root():
    return {
        "message": "Hello from FastAPI",
        "container": hostname
    }


@app.get("/health")
def health():
    return {"status": "healthy"}
