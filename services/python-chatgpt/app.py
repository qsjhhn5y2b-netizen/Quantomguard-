from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
async def index():
    return {"status": "QuantumGuard chat service - FastAPI"}

# Example chat endpoint placeholder
@app.post("/chat")
async def chat(message: dict):
    # Replace with real chat handling logic
    user_text = message.get("text", "")
    return {"reply": f"Echo: {user_text}"}

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("app:app", host="0.0.0.0", port=port, log_level="info")
