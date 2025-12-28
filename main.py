from fastapi import FastAPI

app = FastAPI()

@app.get("/morning")
def say_hello():
    return {"おはよう"}

@app.get("/hello")
def say_hello():
    return {"こんにちは"}

@app.get("/evening")
def say_hello():
    return {"こんばんは"}

@app.get('/')
def root_directory():
    return {
        "message": "これは最初のページだよ",
        "name": "yuga"
    }

