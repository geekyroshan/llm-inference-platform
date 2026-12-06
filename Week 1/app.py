from fastapi import FastAPI
app = FastAPI(title="LLM Inference Platform")

@app.get("/health")
def health_check():
    return {"status":"ok"}