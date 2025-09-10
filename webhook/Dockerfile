FROM python:3.12-slim

WORKDIR /app
COPY webhook_server.py /app/
COPY requirements.txt /app/

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "webhook_server.py"]
