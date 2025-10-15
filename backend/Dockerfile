
FROM python:3.12-slim
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends build-essential ca-certificates && rm -rf /var/lib/apt/lists/*
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY app /app/app
# Render's default exposed port for Docker services is 10000
EXPOSE 10000
ENV PYTHONUNBUFFERED=1
# Use $PORT if provided, otherwise default to 10000
CMD ["sh","-lc","uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-10000}"]

