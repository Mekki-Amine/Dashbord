# Multi-stage build pour le frontend et backend

# Stage 1: Build du frontend
FROM node:18-alpine AS frontend-builder

WORKDIR /app/frontend

# Copier les fichiers de dépendances
COPY frontend/package*.json ./

# Installer les dépendances
RUN npm ci

# Copier le code source
COPY frontend/ ./

# Build le frontend
RUN npm run build

# Stage 2: Backend Python
FROM python:3.11-slim

WORKDIR /app

# Installer les dépendances système
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copier les fichiers de dépendances Python
COPY backend/requirements.txt ./

# Installer les dépendances Python
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code backend
COPY backend/ ./

# Copier le build du frontend depuis le stage précédent
COPY --from=frontend-builder /app/frontend/build ./build

# Créer un utilisateur non-root
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Exposer le port
EXPOSE 5000

# Variables d'environnement par défaut
ENV FLASK_ENV=production
ENV PYTHONUNBUFFERED=1

# Commande pour démarrer avec Gunicorn
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "--timeout", "120", "wsgi:app"]

