# Cricket Ticket Booking API

## Prerequisites

- [uv](https://docs.astral.sh/uv/) installed

## Setup

Install dependencies:

```bash
uv sync
```

## Run

Start the development server:

```bash
uv run fastapi dev main.py
```

The API will be available at `http://127.0.0.1:8000`:

- `GET /` — API status message
- `GET /health` — Health check
- `GET /docs` — Interactive API documentation (Swagger UI)
