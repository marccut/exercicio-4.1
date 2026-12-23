"""API REST de tarefas (TODO list) com armazenamento em memória."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, StrictBool

app = FastAPI(title="API de Tarefas")

# Store em memória: zera quando o processo reinicia.
_tarefas: dict[int, dict] = {}
_proximo_id = 1


class TarefaIn(BaseModel):
    titulo: str


class TarefaUpdate(BaseModel):
    titulo: str
    # StrictBool recusa "true"/"false" enviados como texto.
    concluida: StrictBool


# As rotas são "async def" sem "await": cada uma roda inteira no event loop,
# então dois POSTs simultâneos não recebem o mesmo id (com um único processo).


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/tarefas", status_code=201)
async def criar(tarefa: TarefaIn):
    global _proximo_id
    nova = {"id": _proximo_id, "titulo": tarefa.titulo, "concluida": False}
    _tarefas[_proximo_id] = nova
    _proximo_id += 1
    return nova


def _buscar(tarefa_id: int) -> dict:
    """Devolve a tarefa ou responde 404."""
    if tarefa_id not in _tarefas:
        raise HTTPException(status_code=404, detail="tarefa não encontrada")
    return _tarefas[tarefa_id]


@app.get("/tarefas")
async def listar():
    return list(_tarefas.values())


@app.get("/tarefas/{tarefa_id}")
async def obter(tarefa_id: int):
    return _buscar(tarefa_id)


@app.put("/tarefas/{tarefa_id}")
async def atualizar(tarefa_id: int, dados: TarefaUpdate):
    tarefa = _buscar(tarefa_id)
    tarefa.update(titulo=dados.titulo, concluida=dados.concluida)
    return tarefa
