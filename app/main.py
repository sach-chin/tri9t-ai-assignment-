from fastapi import FastAPI

app = FastAPI(title="tri9t-ai-assignment")

@app.get("/")
def read_root():
    return {"message": "Welcome to tri9t-ai-assignment"}
