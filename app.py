from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from main_agent import main_agent
import os

app = FastAPI()

# Serve static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Serve frontend
@app.get("/")
def home():
    print(os.listdir("static"))
    return FileResponse("static/index.html")

# Chat API
@app.get("/chat")
def chat(query: str):
    response = main_agent(query)
    return {"response": response}

@app.get("/debug")
def debug():
    import os
    return {"files": os.listdir()}