FROM python:3.14-slim

WORKDIR /app

COPY . .

RUN pip install uv
RUN uv sync

CMD ["uv", "run", "python", "pipeline.py"]