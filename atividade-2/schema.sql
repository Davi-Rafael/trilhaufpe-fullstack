-- Atividade 2 · Parte 1: crie as três tabelas.
--
-- Escreva aqui um CREATE TABLE para cada tabela: events, users e registrations.
-- Os nomes de tabela e de coluna precisam bater com os do dados.sql.
-- Leia o atividade-2/README.md para ver as regras que cada tabela precisa garantir.

CREATE TABLE events(
	id integer PRIMARY KEY,
  	title text not NULL,
  	date text NOT NULL,
  	capacity integer CHECK (capacity > 0)
);

create table users(
	id integer PRIMARY KEY,
  	name text not NULL,
  	email text not NULL
);

CREATE TABLE registrations(
	id integer PRIMARY key,
  	event_id integer not NULL,
  	user_id integer not NULL,
  	FOREIGN key (event_id) REFERENCES Events(id),  	
  	FOREIGN key (user_id) REFERENCES Users(id),
    unique(event_id, user_id)
);

