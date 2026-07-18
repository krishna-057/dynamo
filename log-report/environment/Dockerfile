FROM python:3.12.4-slim-bookworm@sha256:a3e58f9399353be051735f09be0316bfdeab571a5c6a24fd78b92df85bcb2d85

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.5.2

WORKDIR /app

RUN mkdir -p /app /logs/verifier
COPY data/access.log /app/access.log
