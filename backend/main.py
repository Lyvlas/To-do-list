from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from bson import ObjectId
from backend.models import Tarefa
from backend.database import collection

app = FastAPI()

# --- Middleware CORS (se precisar consumir API separada) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir arquivos estáticos (CSS/JS)
app.mount("/static", StaticFiles(directory="frontend"), name="static")


# --- Rota para a página inicial ---
@app.get("/")
def raiz():
    return FileResponse("frontend/index.html")

# --- Helpers ---
def tarefa_helper(tarefa) -> dict:
    return {
        "id": str(tarefa["_id"]),
        "titulo": tarefa["titulo"],
        "concluida": tarefa["concluida"]
    }

# --- Rotas da API ---
@app.get("/tarefas")
def listar_tarefas():
    return [tarefa_helper(t) for t in collection.find()]

@app.post("/tarefas")
def criar_tarefa(tarefa: Tarefa):
    nova = {"titulo": tarefa.titulo, "concluida": tarefa.concluida}
    result = collection.insert_one(nova)
    return {"id": str(result.inserted_id)}

@app.put("/tarefas/{tarefa_id}")
def atualizar_tarefa(tarefa_id: str, tarefa: Tarefa):
    result = collection.update_one(
        {"_id": ObjectId(tarefa_id)},
        {"$set": {"titulo": tarefa.titulo, "concluida": tarefa.concluida}}
    )
    if result.matched_count == 0:
        return {"error": "Tarefa não encontrada"}
    return {"msg": "Tarefa atualizada"}

@app.delete("/tarefas/{tarefa_id}")
def deletar_tarefa(tarefa_id: str):
    result = collection.delete_one({"_id": ObjectId(tarefa_id)})
    if result.deleted_count == 0:
        return {"error": "Tarefa não encontrada"}
    return {"msg": "Tarefa removida"}
