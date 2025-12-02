# ───────────── Base Image ─────────────
FROM python:3.11-slim

# ───────────── Set Working Directory ─────────────
WORKDIR /app

# ───────────── System Dependencies ─────────────
# Needed for Postgres driver and building Python packages
RUN apt-get update && \
    apt-get install -y build-essential libpq-dev curl && \
    rm -rf /var/lib/apt/lists/*

# ───────────── Copy and Install Python Dependencies ─────────────
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# ───────────── Copy Project Files ─────────────
COPY . .

# ───────────── Environment Variables ─────────────
ENV PYTHONUNBUFFERED=1
ENV PORT=8000

# ───────────── Initialize Database & Seed Data ─────────────
# Run the seed_data.py file on container start
# Use "python -m" to ensure module imports work
RUN python -m db.seed_data

# ───────────── Run FastAPI ─────────────
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
