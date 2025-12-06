#!/bin/bash

# Script de déploiement manuel (sans Docker)
# Usage: ./deploy-manual.sh

set -e

# Couleurs
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

warn() {
    echo -e "${YELLOW}[WARN]${NC} $1"
}

error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

step() {
    echo -e "${BLUE}[STEP]${NC} $1"
}

# Vérifier les prérequis
if ! command -v python3 &> /dev/null; then
    error "Python 3 n'est pas installé"
    exit 1
fi

if ! command -v node &> /dev/null; then
    error "Node.js n'est pas installé"
    exit 1
fi

if ! command -v npm &> /dev/null; then
    error "npm n'est pas installé"
    exit 1
fi

step "1. Build du frontend..."

cd frontend

# Vérifier .env
if [ ! -f ".env" ]; then
    if [ -f "env.example" ]; then
        info "Création de frontend/.env..."
        cp env.example .env
        warn "⚠️  Modifiez frontend/.env avec votre URL API!"
    fi
fi

info "Installation des dépendances npm..."
npm install

info "Build du frontend..."
npm run build

if [ ! -d "build" ]; then
    error "Le build a échoué"
    exit 1
fi

info "✅ Build du frontend terminé"

step "2. Préparation du backend..."

cd ../backend

# Vérifier .env
if [ ! -f ".env" ]; then
    if [ -f "env.example" ]; then
        info "Création de backend/.env..."
        cp env.example .env
        warn "⚠️  IMPORTANT: Modifiez backend/.env avec vos valeurs!"
        error "   - SECRET_KEY doit être changé"
        error "   - CORS_ORIGINS doit être configuré"
        exit 1
    else
        error "backend/.env n'existe pas. Créez-le manuellement."
        exit 1
    fi
fi

# Vérifier SECRET_KEY
if grep -q "changez-moi\|dev-secret\|your-secret-key" .env; then
    error "⚠️  SECRET_KEY doit être changé en production!"
    exit 1
fi

# Créer venv si nécessaire
if [ ! -d "venv" ]; then
    info "Création de l'environnement virtuel Python..."
    python3 -m venv venv
fi

info "Activation de l'environnement virtuel..."
source venv/bin/activate

info "Installation des dépendances Python..."
pip install --upgrade pip
pip install -r requirements.txt

# Copier le build du frontend
info "Copie du build du frontend..."
mkdir -p build
cp -r ../frontend/build/* build/

info "✅ Backend préparé"

step "3. Test du backend..."

info "Test du serveur (Ctrl+C pour arrêter)..."
info "Si le test fonctionne, vous pouvez créer un service systemd"
info ""

# Tester avec gunicorn
if command -v gunicorn &> /dev/null; then
    info "Démarrage avec Gunicorn..."
    gunicorn -w 4 -b 127.0.0.1:5000 wsgi:app
else
    warn "Gunicorn n'est pas installé. Installation..."
    pip install gunicorn
    info "Démarrage avec Gunicorn..."
    gunicorn -w 4 -b 127.0.0.1:5000 wsgi:app
fi

