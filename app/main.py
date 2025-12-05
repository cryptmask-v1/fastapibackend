from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json
from pydantic import BaseModel
from typing import Optional
import os
from datetime import datetime

# // GET todos
# // POST todo
# // PATCH todo
# // DELETE todo

app = FastAPI()

class TodoModel(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False
    priority: Optional[str] = None
    due_date: Optional[str] = None
    
class TodoUpdateModel(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
    priority: Optional[str] = None
    due_date: Optional[str] = None


# CORS list
list_of_origins = ["https://localhost:5173"]

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)   

# Sample data

# Database file path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "todo.json")


# Get database function
def get_db():
    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = []
    return data

# Save database function
def save_db(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    return True

# Routes
@app.get("/")
async def getAllToDo():
    try:
        todos = get_db()
    except Exception as e:
        return {"message": "error", "data": str(e)}

    return {"message": "success", "data": todos}

@app.post("/")
async def add_todo(todo: TodoModel):
    try:
        todos = get_db()
        new_id = todos[-1]["id"] + 1 if todos else 1

        new_todo = {
            "id": new_id,
            "title": todo.title,
            "description": todo.description,
            "completed": todo.completed,
            "priority": todo.priority,
            "due_date": todo.due_date,
            "created_at": datetime.now().isoformat()
        }

        todos.append(new_todo)
        save_db(todos)
        
        return {"message": "success", "data": new_todo}

    except Exception as e:
        return {"message": "error", "data": str(e)}
    
    
@app.patch("/{todo_id}")
async def update_todo_partial(todo_id: int, todo_data: TodoUpdateModel):

    todos = get_db()
    

    for index, item in enumerate(todos):
        if item["id"] == todo_id:
            incoming_data = todo_data.dict(exclude_unset=True)
            todos[index].update(incoming_data)
            save_db(todos)
            return {"message": "Only requested field changed", "data": todos[index]}
            
    return {"message": "ID not found"}
    
    
@app.delete("/{todo_id}")
async def delete_todo(todo_id: int):
    try:
        todos = get_db()
        for index, item in enumerate(todos):
            if item["id"] == todo_id:
                deleted_todo = todos.pop(index)
                save_db(todos)
                return {"message": "success", "data": deleted_todo}
        return {"message": "error", "data": "Todo not found"}
    except Exception as e:
        return {"message": "error", "data": str(e)}