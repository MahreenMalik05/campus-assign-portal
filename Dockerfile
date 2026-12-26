FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV DATA_DIR=/app/data
ENV PORT=5000
ENV PYTHONUNBUFFERED=1

RUN mkdir -p /app/data

EXPOSE 5000

CMD ["python", "app.py"]
