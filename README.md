# FastAPI + Motor + MongoDB: API de Usuários

## Descrição  

API simples para cadastro e consulta de usuários, usando FastAPI, Motor (MongoDB async), e Pydantic v2. Permite operações CRUD completas com validações e filtros.

## Requisitos  

- Docker e Docker Compose
- (Opcional) Python 3.12+ para rodar localmente

## Subindo o projeto com Docker Compose

1. Clone o repositório e acesse a pasta do projeto:

   ```sh
   git clone https://github.com/aksaraymalaklisi/atividade_fastapi.git
   cd atividade_fastapi
   ```

2. Execute:

   ```sh
   docker compose up
   ```

3. Acesse a API em [http://localhost:8000/users](http://localhost:8000/users) (atualmente, não há rotas na raíz)
4. Documentação automática: [http://localhost:8000/docs](http://localhost:8000/docs)

## Endpoints principais

- `POST /users` — Cria usuário (name, email, age, is_active)
- `GET /users` — Lista usuários, busca por nome, filtros por idade, ativo, paginação
- `GET /users/{id}` — Busca usuário por id
- `PUT /users/{id}` — Atualiza usuário
- `DELETE /users/{id}` — Remove usuário

## Exemplo de payload para criação  

```json
{
  "name": "João Silva",
  "email": "joao@email.com",
  "age": 30,
  "is_active": true
}
```

## Variáveis de ambiente  

- `MONGODB_URI` — URI do MongoDB (default: mongodb://mongo:27017)
- `MONGODB_DATABASE` — Nome do banco (default: cachacho)

## Rodando localmente (sem Docker)  

1. Instale dependências:  

   ```sh
   pip install -r requirements.txt
   ```

2. Configure a `.env`.
3. Execute:

   ```sh
   uvicorn app.main:app --reload
   ```
