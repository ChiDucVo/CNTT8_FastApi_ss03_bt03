from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": False
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": False
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": False
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False
    },
    {
        "id": 6,
        "title": "Computer nice",
        "author": "Vũ Hồng Hà",
        "category": "marketing",
        "year": 2026,
        "is_available": False
    }
]

@app.get("/books/statistics")
def get_books_statistics():
    total_books = len(books)
    available_books = 0
    borrowed_books = 0

    for count in books:
        if count["is_available"] == True:
            available_books += 1

        if count["is_available"] == False:
            borrowed_books += 1

    return {
        "total_books" : total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories")
def get_books_categories():
    categories = list(set(book["category"] for book in books))

    return {
    "categories":categories 
}

@app.get("/books/latest")
def get_books_latest():
    latest = max(books, key=lambda book: book["year"])
    
   
    return latest
    
