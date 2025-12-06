#!/bin/bash

# Script pour créer les fichiers .env à partir des exemples

echo "🔧 Configuration des fichiers .env..."

# Backend .env
if [ ! -f "backend/.env" ]; then
    echo "📝 Création de backend/.env..."
    cp backend/env.example backend/.env
    echo "✅ backend/.env créé"
    echo "⚠️  N'oubliez pas de modifier backend/.env avec vos valeurs de production!"
else
    echo "ℹ️  backend/.env existe déjà"
fi

# Frontend .env
if [ ! -f "frontend/.env" ]; then
    echo "📝 Création de frontend/.env..."
    cp frontend/env.example frontend/.env
    echo "✅ frontend/.env créé"
    echo "⚠️  N'oubliez pas de modifier frontend/.env avec REACT_APP_API_URL!"
else
    echo "ℹ️  frontend/.env existe déjà"
fi

echo ""
echo "✅ Configuration terminée!"
echo ""
echo "Prochaines étapes:"
echo "1. Éditez backend/.env et changez SECRET_KEY et CORS_ORIGINS"
echo "2. Éditez frontend/.env et changez REACT_APP_API_URL"
echo "3. Exécutez ./deploy.sh pour déployer"

