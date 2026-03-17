import fastapi

app = fastapi.FastAPI()

@app.post("/chat/completions")
async def chat_completions(request: fastapi.Request):
    print("Received request:", await request.json())

    return {
        "choices": [
            {
                "finish_reason": "stop",
                "index": 0,
                "message": {
                    "content": "Hello, how can I assist you today?",
                    "role": "assistant"
                }
            }
        ],
        "created": 1234567890,
        "id": "fake-id",
        "model": "gpt-3.5-turbo",
        "object": "chat.completion"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
