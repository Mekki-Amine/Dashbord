# 🚀 Déploiement Rapide

Guide rapide pour déployer votre application en 5 minutes.

## Option 1: Docker (Le plus simple) ⭐

### Sur Linux/Mac:

```bash
# 1. Configurer les variables d'environnement
cp backend/env.example backend/.env
cp frontend/env.example frontend/.env

# 2. Éditer backend/.env et changer SECRET_KEY
nano backend/.env  # Changez SECRET_KEY et CORS_ORIGINS

# 3. Éditer frontend/.env avec votre URL
nano frontend/.env  # Changez REACT_APP_API_URL

# 4. Déployer
docker-compose up -d --build

# 5. Vérifier
docker-compose ps
docker-compose logs -f
```

### Sur Windows:

```powershell
# 1. Configurer les variables d'environnement
copy backend\env.example backend\.env
copy frontend\env.example frontend\.env

# 2. Éditer backend\.env (avec Notepad ou votre éditeur)
#    - Changez SECRET_KEY
#    - Changez CORS_ORIGINS

# 3. Éditer frontend\.env
#    - Changez REACT_APP_API_URL

# 4. Déployer
docker-compose up -d --build

# 5. Vérifier
docker-compose ps
docker-compose logs -f
```

## Option 2: Manuel (Sans Docker)

### Sur Linux:

```bash
# 1. Build le frontend
cd frontend
npm install
npm run build

# 2. Préparer le backend
cd ../backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# 3. Configurer .env
cp env.example .env
nano .env  # Changez SECRET_KEY et CORS_ORIGINS

# 4. Copier le build
cp -r ../frontend/build ./build

# 5. Démarrer avec Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 wsgi:app
```

## ⚠️ Configuration Importante

### Backend (.env)

```env
FLASK_ENV=production
SECRET_KEY=votre-cle-secrete-ici  # ⚠️ CHANGEZ-MOI!
CORS_ORIGINS=https://votre-domaine.com
```

**Générer une clé secrète:**
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### Frontend (.env)

```env
REACT_APP_API_URL=https://votre-domaine.com
```

## 🔍 Vérification

```bash
# Tester le backend
curl http://localhost:5000/api/auth/check

# Ouvrir dans le navigateur
http://localhost:5000
```

## 📚 Documentation Complète

Voir `DEPLOY.md` pour la documentation complète avec:
- Configuration Nginx
- Service Systemd
- SSL/HTTPS
- Dépannage

## 🆘 Problèmes?

1. **Backend ne démarre pas:** Vérifiez `docker-compose logs backend`
2. **Erreurs CORS:** Vérifiez `CORS_ORIGINS` dans `backend/.env`
3. **Frontend ne charge pas:** Vérifiez que le build existe dans `backend/build`

