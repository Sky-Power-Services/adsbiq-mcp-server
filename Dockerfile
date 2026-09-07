FROM python:3.12-slim

WORKDIR /app

RUN useradd --create-home --uid 10001 mcp
COPY adsbiq_mcp.py /app/adsbiq_mcp.py

USER mcp
ENV PYTHONUNBUFFERED=1

ENTRYPOINT ["python", "/app/adsbiq_mcp.py"]
