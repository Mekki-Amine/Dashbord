# 🚀 Guide de Déploiement Rapide

## Déploiement Rapide avec Docker (Recommandé)

### 1. Préparer les variables d'environnement

```bash
# Créer un fichier .env à la racine
cat > .env << EOF
SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
CORS_ORIGINS=https://votre-domaine.com
REACT_APP_API_URL=https://votre-domaine.com/api
EOF
```

### 2. Build et Déployer

```bash
# Avec Docker Compose
docker-compose up -d --build

# Ou avec le script de déploiement
chmod +x deploy.sh
./deploy.sh production
```

## Déploiement Manuel (Sans Docker)

### 1. Backend

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Éditez .env avec vos valeurs
gunicorn -w 4 -b 0.0.0.0:5000 wsgi:app
```

### 2. Frontend

```bash
cd frontend
npm install
cp .env.example .env
# Éditez .env avec REACT_APP_API_URL
npm run build
# Copiez build/ dans backend/
```

### 3. Nginx (Optionnel mais recommandé)

Utilisez le fichier `nginx.conf` fourni et adaptez-le à votre configuration.

## Vérification

1. Backend: `curl http://localhost:5000/api/auth/check`
2. Frontend: Ouvrez `http://localhost` dans votre navigateur

## Support

Consultez `DEPLOYMENT_GUIDE.md` pour plus de détails.

