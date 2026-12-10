# smd-app
ledger: the balances and spending of your accounts, with a command line, a REST API and a web page.

## Run the app with Docker

Docker Compose starts three containers: `db` (PostgreSQL), `api` (the FastAPI API) and `web` (nginx, serving the page in `frontend/`).

1. Copy the example settings and choose your own password for the database (letters and numbers only):

        cp .env.example .env

   Then edit `.env` and replace `change-me`. The file `.env` is never committed.

2. Build and start everything:

        docker compose up --build

   Add `-d` to run it in the background.

3. Open the page at http://localhost:8080. The API is at http://localhost:8000/api, and its documentation at http://localhost:8000/docs.

4. The database starts empty. To load the transactions of the CSV file, run from your laptop, with the password of `.env`:

        DATABASE_URL=postgresql://ledger:<password>@localhost:5432/ledger uv run ledger import

5. Stop it with `docker compose down`. The data is kept in the volume `pgdata`, so it is still there the next time. `docker compose down -v` deletes the data too.

## Settings

The settings are read from environment variables, in `src/ledger/settings.py`:

- `DATABASE_URL`: the database. Default: `sqlite:///ledger.db`.
- `CORS_ORIGINS`: the origins of the pages that may call the API, separated by commas. Default: `http://localhost:5500,http://127.0.0.1:5500`.

## Run it without Docker

    uv sync
    uv run ledger import
    uv run fastapi dev src/ledger/api.py
    uv run python -m http.server 5500 --directory frontend

Then open http://localhost:5500. To run the tests: `uv run pytest`.