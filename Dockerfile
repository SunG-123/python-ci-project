FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app/

CMD ["python", "-c", "from app.discount import calculate_discount; print('Python application running inside Docker!')"]
