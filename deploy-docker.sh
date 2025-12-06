#!/bin/bash

# Script de déploiement avec Docker
# Usage: ./deploy-docker.sh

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

# Vérifier Docker
if ! command -v docker &> /dev/null; then
    error "Docker n'est pas installé. Installez Docker d'abord."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    error "Docker Compose n'est pas installé. Installez Docker Compose d'abord."
    exit 1
fi

step "1. Vérification des fichiers d'environnement..."

# Vérifier backend/.env
if [ ! -f "backend/.env" ]; then
    warn "backend/.env n'existe pas"
    if [ -f "backend/env.example" ]; then
        info "Création de backend/.env depuis env.example..."
        cp backend/env.example backend/.env
        warn "⚠️  IMPORTANT: Modifiez backend/.env avec vos valeurs de production!"
        warn "   - SECRET_KEY doit être changé"
        warn "   - CORS_ORIGINS doit être configuré"
        read -p "Appuyez sur Entrée après avoir modifié backend/.env..."
    else
        error "backend/env.example n'existe pas. Créez backend/.env manuellement."
        exit 1
    fi
fi

# Vérifier frontend/.env
if [ ! -f "frontend/.env" ]; then
    warn "frontend/.env n'existe pas"
    if [ -f "frontend/env.example" ]; then
        info "Création de frontend/.env depuis env.example..."
        cp frontend/env.example frontend/.env
        warn "⚠️  IMPORTANT: Modifiez frontend/.env avec votre URL API!"
        read -p "Appuyez sur Entrée après avoir modifié frontend/.env..."
    else
        warn "frontend/env.example n'existe pas. Créez frontend/.env manuellement."
    fi
fi

step "2. Vérification de SECRET_KEY..."

if grep -q "changez-moi\|dev-secret\|your-secret-key" backend/.env 2>/dev/null; then
    error "⚠️  SECRET_KEY doit être changé en production!"
    error "   Générez une clé avec: python -c \"import secrets; print(secrets.token_urlsafe(32))\""
    exit 1
fi

step "3. Build et démarrage des conteneurs Docker..."

info "Build des images..."
docker-compose build

info "Démarrage des conteneurs..."
docker-compose up -d

step "4. Vérification du statut..."

sleep 5

if docker-compose ps | grep -q "Up"; then
    info "✅ Les conteneurs sont démarrés!"
    docker-compose ps
else
    error "❌ Certains conteneurs ne sont pas démarrés"
    docker-compose ps
    error "Consultez les logs: docker-compose logs"
    exit 1
fi

step "5. Vérification de la santé du backend..."

sleep 3

if curl -f http://localhost:5000/api/auth/check &>/dev/null; then
    info "✅ Le backend répond correctement!"
else
    warn "⚠️  Le backend ne répond pas encore. Vérifiez les logs:"
    warn "   docker-compose logs backend"
fi

info ""
info "✅ Déploiement terminé!"
info ""
info "Commandes utiles:"
info "  - Voir les logs: docker-compose logs -f"
info "  - Arrêter: docker-compose down"
info "  - Redémarrer: docker-compose restart"
info "  - Statut: docker-compose ps"
info ""
info "L'application devrait être accessible sur:"
info "  - http://localhost (si nginx est configuré)"
info "  - http://localhost:5000 (backend directement)"

