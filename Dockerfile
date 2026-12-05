
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY data/sample_conversations.json ./data/sample_conversations.json

CMD ["python", "-m", "src.runner"]
