FROM python:3.12.14-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

COPY --from=public.ecr.aws/awsguru/aws-lambda-adapter:1.1.0 \
    /lambda-adapter /opt/extensions/lambda-adapter

ENV PORT=8080

WORKDIR /var/task

COPY requirements.txt .

RUN uv pip install --system --no-cache -r requirements.txt

COPY src/ ./src/ 
COPY backend/ ./backend/ 

WORKDIR /var/task/backend

CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT}"]