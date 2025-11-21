from datetime import datetime
from fastapi import FastAPI,HTTPException
from pydantic import BaseModel


app = FastAPI()

class Todo(BaseModel):
    id:int
    title:str
    created_at:datetime  = datetime.now()
    updated_at:datetime  = datetime.now()
    status:bool = False
class TodoUpdate(BaseModel):
    title:str 
    updated_at:datetime   
 
todos = []

@app.get("/todos")
def get_todos():
    return todos

@app.post("/todos")
def add_todos(todo:Todo):
    todos.append(todo)
    return {"message": "Added"}

@app.delete("/todos/{id}")
def del_todos(id:int): 
    for todo in todos:
        if todo.id == id:
            todos.remove(todo)
            return {"message":"Deleted"}
    raise HTTPException(status_code=404, detail="Todo not found")
        
@app.put("/todos/{id}")
def upd_todos(id:int, data:TodoUpdate): 
    for todo in todos:
        if todo.id == id:
            todo.title = data.title
            todo.updated_at = datetime.now()
            return {"message":"Updated", "todo":todo}
    raise HTTPException(status_code=404, detail="Todo not found")

@app.patch("/todos/{id}/toggle")
def toggle_todos(id:int): 
    for todo in todos:
        if todo.id == id:
            todo.status = not todo.status
            todo.updated_at = datetime.now()
            return {"message":"Toggle", "todo":todo}
    raise HTTPException(status_code=404, detail="Todo not found")
