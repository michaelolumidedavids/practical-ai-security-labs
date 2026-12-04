# Labs 6.1 and 6.2: a small image for the Chapter 4 service (old, vulnerable pins on purpose)
FROM python:3.12-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
CMD ["python", "app.py"]
