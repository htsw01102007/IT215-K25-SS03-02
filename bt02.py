from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Tran Van B",
        "category": "web",
        "year": 2021,
        "is_available": False
    }
]

@app.get("/books/available")
def available_books():
    result = []
    for b in books:
        if b["is_available"]:
            result.append(b)
    return result

@app.get("/books/borrowed")
def not_available_books():
    result = []
    for b in books:
        if not b["is_available"]:
            result.append(b)
    return result