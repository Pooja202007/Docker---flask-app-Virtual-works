# Containerised Flask App with PostgreSQL

Tiny Flask app in Docker. `/health` returns `ok`; `/` counts visits in PostgreSQL
(stored in a named volume, so data survives restarts).

## Files

`app.py`, `requirements.txt`, `Dockerfile`, `.dockerignore`, `docker-compose.yml`, `.env.example`

## Run (Docker Desktop required)

```bash
git clone <your-repo-url>
cd <repo-folder>
cp .env.example .env      # Windows PowerShell: copy .env.example .env
docker compose up --build
```

- http://localhost:8080/health -> `ok`
- http://localhost:8080/       -> `{"message":"Hello from Docker!","total_visits":1}`

## Build and run the image only

```bash
docker build -t myapp .
docker run -p 8080:8080 myapp
```

`/health` works; `/` reports the database is unreachable (no database in this mode).

## Check data persistence

```bash
docker compose down       # keeps the named volume
docker compose up -d
```

Visit `http://localhost:8080/` again: the counter continues instead of resetting.
`docker compose down -v` deletes the data.

## Configuration

Settings come from environment variables (`.env`, see `.env.example`):
`POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`. No real passwords are committed.

## Screenshot

![Running app](app.jpeg)

## docker ps output

```
CONTAINER ID   IMAGE                COMMAND                  CREATED          STATUS                    PORTS                                         NAMES
cdf5b81fef49   myapp-web            "gunicorn --bind 0.0…"   19 minutes ago   Up 19 minutes             0.0.0.0:8080->8080/tcp, [::]:8080->8080/tcp   myapp-web
cb78ebcf77be   postgres:16-alpine   "docker-entrypoint.s…"   19 minutes ago   Up 19 minutes (healthy)   5432/tcp                                      myapp-db
```
