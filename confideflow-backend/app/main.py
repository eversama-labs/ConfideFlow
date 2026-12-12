from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.get("/chat")
async def chat():
    return "This is the chat endpoint. You can implement your chat logic here."