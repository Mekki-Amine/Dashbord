#!/bin/bash

# Script de déploiement automatique
# Usage: ./deploy.sh [production|development]

set -e

ENVIRONMENT=${1:-production}

echo "🚀 Déploiement en mode: $ENVIRONMENT"

# Couleurs pour les messages
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Fonction pour afficher les messages
info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Vérifier que nous sommes dans le bon répertoire
if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    error "Ce script doit être exécuté depuis la racine du projet"
    exit 1
fi

# Étape 1: Build du frontend
info "📦 Build du frontend..."
cd frontend

# Vérifier si .env existe
if [ ! -f ".env" ]; then
    warn ".env n'existe pas, copie de .env.example..."
    cp .env.example .env 2>/dev/null || warn ".env.example n'existe pas"
fi

npm install
npm run build

if [ ! -d "build" ]; then
    error "Le build du frontend a échoué"
    exit 1
fi

info "✅ Build du frontend terminé"

# Étape 2: Copier le build dans le backend
info "📋 Copie du build dans le backend..."
cd ..
cp -r frontend/build backend/build 2>/dev/null || mkdir -p backend/build && cp -r frontend/build/* backend/build/

# Étape 3: Vérifier les dépendances backend
info "🐍 Vérification des dépendances Python..."
cd backend

if [ ! -f ".env" ]; then
    warn ".env n'existe pas, copie de .env.example..."
    cp .env.example .env 2>/dev/null || warn ".env.example n'existe pas"
    error "⚠️  IMPORTANT: Modifiez backend/.env avec vos valeurs de production!"
    exit 1
fi

# Vérifier que SECRET_KEY est défini en production
if [ "$ENVIRONMENT" = "production" ]; then
    if grep -q "changez-moi\|dev-secret" .env; then
        error "⚠️  SECRET_KEY doit être changé en production!"
        exit 1
    fi
fi

info "✅ Configuration vérifiée"

# Étape 4: Installation des dépendances (optionnel, si virtualenv)
if [ -d "venv" ] || [ -d "../venv" ]; then
    info "📦 Installation des dépendances Python..."
    if [ -d "venv" ]; then
        source venv/bin/activate
    else
        source ../venv/bin/activate
    fi
    pip install -r requirements.txt --quiet
fi

cd ..

info "✅ Déploiement terminé!"
info ""
info "Pour démarrer le serveur:"
info "  - Avec Gunicorn: cd backend && gunicorn -w 4 -b 0.0.0.0:5000 wsgi:app"
info "  - Avec Docker: docker-compose up -d"
info "  - Avec systemd: sudo systemctl start dashboard-backend"

