FROM python:3.14.3-slim

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

COPY pyproject.toml uv.lock ./

RUN uv venv /app/.venv

ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8000