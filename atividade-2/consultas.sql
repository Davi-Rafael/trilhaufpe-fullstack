-- Atividade 2 · Parte 2: escreva uma consulta (SELECT) embaixo de cada marcador.
-- Não apague nem renomeie as linhas "-- Q1", "-- Q2"... os testes usam elas para achar cada resposta.
-- Selecione exatamente as colunas pedidas, na ordem pedida.

-- Q1 · Título e data de todos os eventos, do mais cedo para o mais tarde.

select title, date
from events
order by date;

-- Q2 · Títulos dos eventos com capacidade de pelo menos 30 pessoas, em ordem alfabética.

select title
from events
where capacity >= 30
order by title;

-- Q3 · Nomes de quem está inscrito na "Oficina de Python", em ordem alfabética.

select users.name
from users
join registrations on registrations.user_id = users.id 
join events ON registrations.event_id = events.id
WHERE events.title = 'Oficina de Python'
order by users.name;


-- Q4 · Títulos dos eventos em que a Carla está inscrita, em ordem alfabética.

select events.title
from events
join registrations on registrations.event_id = events.id 
join users ON registrations.user_id = users.id
WHERE users.name = 'Carla'
order by title;

-- Q5 · Para cada evento com inscrições: o título e o número de inscritos,
--      do mais cheio para o mais vazio (empate: ordem alfabética do título).

select events.title, count(*)
from events
join registrations on events.id = registrations.event_id
group by events.title, events.id
order by count(*) DESC, events.title;