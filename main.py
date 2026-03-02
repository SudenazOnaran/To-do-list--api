from fastapi import FastAPI, HTTPException
from pydantic import BaseModel,Field
from typing import List, Optional
#FastAPI uygulamasını başlat
app=FastAPI()

# --- Pydantic Model ---
class Todo(BaseModel):
    task: str=Field(...,min_length=1, description="Yapılacak görevin adı")
    completed: bool = False


# --- Veri Deposu ---
todos = []


#Get metodu ile tüm yapılacakları listele

# --- CRUD ENDPOINTLERİ ---

# CREATE
@app.post("/todos", response_model=Todo)
def create_todo(todo: Todo):
    todo_data = todo.dict()
    todo_data["id"] = len(todos) + 1  # id otomatik
    todos.append(todo_data)
    return todo_data

# READ - tüm liste
@app.get("/todos", response_model=List[Todo])
def get_todos():
    return todos


# READ - tamamlanan görevler
@app.get("/todos/completed", response_model=List[Todo])
def get_completed_todos():
    return [todo for todo in todos if todo["completed"]]

# READ - arama endpoint
@app.get("/todos/search", response_model=List[Todo])
def search_todos(q: str):
    return [todo for todo in todos if q.lower() in todo["task"].lower()]

# UPDATE
@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, updated_todo: Todo):
    for todo in todos:
        if todo["id"] == todo_id:
            todo_data = updated_todo.dict()
            todo_data["id"] = todo["id"]  # id değişmez
            todos[todos.index(todo)] = todo_data
            return todo_data
    raise HTTPException(status_code=404, detail="Yapılacak bulunamadı")

# DELETE
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            todos.remove(todo)
            return {"message": "Yapılacak silindi"}
    raise HTTPException(status_code=404, detail="Yapılacak bulunamadı")