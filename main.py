from fastapi import FastAPI
from pydantic import BaseModel

# FastAPI() crea la aplicación — es el objeto central que recibe
# todos los requests HTTP y los despacha al handler correcto.
app = FastAPI(title="API de Tareas", version="0.1.0")


@app.get("/")
def raiz():
    """Endpoint de bienvenida — responde a GET /"""
    return {"mensaje": "Bienvenido a la API de Tareas"}

class Task(BaseModel):
    id: int
    title: str
    completed: bool = False

tasks = []

@app.post("/tasks") #No debe incluir verbos. Sí es REST, "/tasks/add" => Bad.
def create_task(task: Task):
    tasks.append(task)
    return {"message": "Task Created and Added to tasks DB (array list)."}
    



