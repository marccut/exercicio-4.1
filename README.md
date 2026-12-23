# Exercício 4.1 — API REST de uma aplicação de TODO list (POST/GET/PUT)

**Aluno:** Marcelo Cutrim Carvalho
**Disciplina:** IDP-TD 2026
**Framework usado:** FastAPI + Uvicorn

---

## O que esta API faz

API REST que serve de **backend de uma aplicação de TODO list**: gerencia
**tarefas** (`{id, titulo, concluida}`), com armazenamento em memória, rodando em
`http://localhost:8000`. Implementa POST (criar), GET (ler) e PUT (atualizar).

## Estrutura

- [app/main.py](app/main.py) — implementação da API
- [requirements.txt](requirements.txt) — dependências (`fastapi`, `uvicorn`)
- [`.autograde-exercise`](.autograde-exercise) — marcador do autograder (conteúdo: `4.1`)

## Como rodar

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

## Como validar

Com a API rodando (recém-reiniciada, store vazio), em outro terminal dentro do repo:

```bash
autograde validar 4.1
```

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | liveness — `{"status":"ok"}` |
| POST | `/tarefas` | cria tarefa a partir de `{"titulo": "..."}` (201) |
| GET | `/tarefas/{id}` | lê uma tarefa (404 se não existe) |
| GET | `/tarefas` | lista todas |
| PUT | `/tarefas/{id}` | atualiza `titulo` e `concluida` (404 se não existe) |

## Decisões de implementação

- **FastAPI:** valida o corpo das requisições com Pydantic e responde 422 quando
  falta um campo ou o tipo está errado.
- **Store:** um `dict` indexado pelo `id`, com um contador que começa em 1. Os
  dados se perdem ao reiniciar, como pede o contrato.
- **`concluida` estrito:** `StrictBool` recusa `"true"`/`"false"` como texto.
- **404:** GET e PUT usam a mesma função de busca.
- **Concorrência:** rotas `async def` sem `await`, para que o contador não seja
  disputado. Vale para um único processo do Uvicorn.
