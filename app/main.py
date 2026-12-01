"""API de eventos do Trilha UFPE · Atividade 1.

Rode o servidor com:
    uvicorn app.main:app --reload

E abra a documentação interativa em http://127.0.0.1:8000/docs
"""
from datetime import date

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Eventos do Trilha")


class EventInput(BaseModel):
    """O contrato: o que o cliente precisa mandar para criar um evento."""

    title: str = Field(min_length=1)
    date: date
    capacity: int = Field(gt=0)


# "Banco" em memória: um dicionário que liga o id ao evento.
# Ele some toda vez que o servidor reinicia (na Aula 8 isso vira um banco de verdade).
events = {
    1: {"id": 1, "title": "Oficina de Python", "date": date(2026, 10, 10), "capacity": 2},
}


@app.get("/events")
def list_events():
    """Lista todos os eventos. Já está pronto: use como modelo."""
    return list(events.values())


@app.get("/events/{event_id}")
def get_event(event_id: int):
    # TODO 1: devolva o evento com esse id.
    #         Se ele não existir, responda 404 com detail="Evento não encontrado".
    for i in range(len(list_events())):
        for j, k in list_events()[i].items():
            if j == 'id' and k == event_id:
                return(list_events()[i])
    raise HTTPException(status_code=404, detail="Evento não encontrado")


@app.post("/events", status_code=201)
def create_event(event: EventInput):
    # TODO 2: crie o evento com um id novo, guarde em `events` e devolva o evento criado.
    # TODO 3: recuse com 422 um título vazio e uma capacidade menor ou igual a zero.
    #         Dica: isso se resolve no EventInput, com o Field do Pydantic.
    if len(events) > 0:
        atual = max(events.keys()) + 1
    else:
        atual = 1
    evento = {"id": atual, "title": event.title, "date": event.date, "capacity": event.capacity}
    events.update({atual: evento})
    return(evento)


@app.delete("/events/{event_id}", status_code=204)
def delete_event(event_id: int):
    # TODO 4: apague o evento. A resposta 204 não tem corpo.
    found = False
    for i in events.keys():
        if i == event_id:
            found = True
    if found:
        events.pop(event_id)
    else:
        raise HTTPException(status_code=404, detail="Evento não encontrado") # Se ele não existir, responda 404 com detail="Evento não encontrado".