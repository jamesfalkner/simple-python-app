FROM docker.io/library/python:3.12 AS builder

WORKDIR /build

COPY requirements.txt .
RUN ["pip", "install", "--no-cache-dir", "--target=/build/deps", "-r", "requirements.txt"]

FROM docker.io/library/python:3.12

WORKDIR /app

COPY --from=builder /build/deps /usr/local/lib/python3.12/site-packages

COPY app.py .

ENV PYTHONUNBUFFERED=1

ENTRYPOINT ["python3", "app.py"]
