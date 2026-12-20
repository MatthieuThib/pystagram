ARG PYTHON_VERSION=3.15
FROM python:${PYTHON_VERSION}-slim

WORKDIR /app

COPY pyproject.toml README.rst LICENSE ./
COPY pystagram ./pystagram

RUN python -m pip install --no-cache-dir .
