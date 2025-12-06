# 🚀 Guide de Déploiement Complet

Ce guide vous aidera à déployer votre application Dashboard Power BI (Backend Flask + Frontend React) en production.

## 📋 Table des Matières

1. [Prérequis](#prérequis)
2. [Option 1: Déploiement avec Docker (Recommandé)](#option-1-déploiement-avec-docker-recommandé)
3. [Option 2: Déploiement Manuel avec Gunicorn + Nginx](#option-2-déploiement-manuel-avec-gunicorn--nginx)
4. [Option 3: Déploiement sur VPS/Serveur Dédié](#option-3-déploiement-sur-vpsserveur-dédié)
5. [Configuration des Variables d'Environnement](#configuration-des-variables-denvironnement)
6. [Tests Post-Déploiement](#tests-post-déploiement)
7. [Dépannage](#dépannage)

---

## Prérequis

- **Serveur Linux** (Ubuntu 20.04+ recommandé)
- **Docker et Docker Compose** (pour Option 1)
- **Python 3.8+** (pour Option 2)
- **Node.js 16+ et npm** (pour Option 2)
- **Nginx** (pour Option 2)
- **Certificat SSL** (Let's Encrypt recommandé)

---

## Option 1: Déploiement avec Docker (Recommandé)

### Étape 1: Préparer les fichiers d'environnement

```bash
# Créer les fichiers .env
cp backend/env.example backend/.env
cp frontend/env.example frontend/.env
```

### Étape 2: Configurer backend/.env

```env
FLASK_ENV=production
SECRET_KEY=votre-cle-secrete-tres-longue-et-aleatoire-ici
CORS_ORIGINS=https://votre-domaine.com,https://www.votre-domaine.com
```

**⚠️ IMPORTANT:** Générez une clé secrète forte:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### Étape 3: Configurer frontend/.env

```env
REACT_APP_API_URL=https://votre-domaine.com
```

### Étape 4: Build et Déployer avec Docker

```bash
# Build et démarrer les conteneurs
docker-compose up -d --build

# Vérifier les logs
docker-compose logs -f

# Vérifier le statut
docker-compose ps
```

### Étape 5: Configuration Nginx (si nécessaire)

Si vous utilisez un reverse proxy externe, configurez-le pour pointer vers le conteneur nginx sur le port 80.

---

## Option 2: Déploiement Manuel avec Gunicorn + Nginx

### Étape 1: Préparer le Backend

```bash
cd backend

# Créer un environnement virtuel
python3 -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Créer le fichier .env
cp env.example .env
# Éditer .env avec vos valeurs
nano .env
```

### Étape 2: Build le Frontend

```bash
cd ../frontend

# Installer les dépendances
npm install

# Créer le fichier .env
cp env.example .env
# Éditer .env avec votre URL API
nano .env

# Build le frontend
npm run build

# Copier le build dans le backend
cp -r build ../backend/
```

### Étape 3: Tester le Backend

```bash
cd ../backend
source venv/bin/activate
gunicorn -w 4 -b 127.0.0.1:5000 wsgi:app
```

### Étape 4: Créer un Service Systemd

Créez `/etc/systemd/system/dashboard-backend.service`:

```ini
[Unit]
Description=Dashboard Power BI Backend
After=network.target

[Service]
Type=notify
User=www-data
Group=www-data
WorkingDirectory=/chemin/vers/votre/projet/backend
Environment="PATH=/chemin/vers/votre/projet/backend/venv/bin"
EnvironmentFile=/chemin/vers/votre/projet/backend/.env
ExecStart=/chemin/vers/votre/projet/backend/venv/bin/gunicorn \
    -w 4 \
    -b 127.0.0.1:5000 \
    --timeout 120 \
    --access-logfile - \
    --error-logfile - \
    wsgi:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Activez et démarrez le service:

```bash
sudo systemctl daemon-reload
sudo systemctl enable dashboard-backend
sudo systemctl start dashboard-backend
sudo systemctl status dashboard-backend
```

### Étape 5: Configuration Nginx

Créez `/etc/nginx/sites-available/dashboard`:

```nginx
# Redirection HTTP vers HTTPS
server {
    listen 80;
    server_name votre-domaine.com www.votre-domaine.com;
    
    # Pour Let's Encrypt
    location /.well-known/acme-challenge/ {
        root /var/www/html;
    }
    
    location / {
        return 301 https://$server_name$request_uri;
    }
}

# Configuration HTTPS
server {
    listen 443 ssl http2;
    server_name votre-domaine.com www.votre-domaine.com;

    # Certificats SSL (Let's Encrypt)
    ssl_certificate /etc/letsencrypt/live/votre-domaine.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/votre-domaine.com/privkey.pem;
    
    # Configuration SSL sécurisée
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;
    ssl_session_cache shared:SSL:10m;
    ssl_session_timeout 10m;

    # Root pour les fichiers statiques
    root /chemin/vers/votre/projet/backend/build;
    index index.html;

    # Logs
    access_log /var/log/nginx/dashboard-access.log;
    error_log /var/log/nginx/dashboard-error.log;

    # API Backend - Proxy vers Gunicorn
    location /api {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Forwarded-Host $host;
        proxy_set_header X-Forwarded-Port $server_port;
        
        # Timeouts pour les requêtes longues
        proxy_read_timeout 120s;
        proxy_connect_timeout 120s;
        proxy_send_timeout 120s;
    }

    # Fichiers statiques du frontend
    location / {
        try_files $uri $uri/ /index.html;
    }

    # Cache pour les assets statiques
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2|ttf|eot|mp3)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }

    # Sécurité
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
}
```

Activez la configuration:

```bash
sudo ln -s /etc/nginx/sites-available/dashboard /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### Étape 6: Installer SSL avec Let's Encrypt

```bash
sudo apt-get update
sudo apt-get install certbot python3-certbot-nginx
sudo certbot --nginx -d votre-domaine.com -d www.votre-domaine.com
```

---

## Option 3: Déploiement sur VPS/Serveur Dédié

### Script de Déploiement Automatique

Utilisez le script `deploy.sh`:

```bash
chmod +x deploy.sh
./deploy.sh production
```

Le script va:
1. Build le frontend
2. Copier le build dans le backend
3. Vérifier les configurations
4. Préparer le déploiement

---

## Configuration des Variables d'Environnement

### Backend (.env)

```env
# Environnement
FLASK_ENV=production

# Sécurité (OBLIGATOIRE en production)
SECRET_KEY=votre-cle-secrete-tres-longue-et-aleatoire

# CORS - Liste des domaines autorisés (séparés par des virgules)
CORS_ORIGINS=https://votre-domaine.com,https://www.votre-domaine.com

# Port (optionnel, par défaut 5000)
PORT=5000
```

### Frontend (.env)

```env
# URL de l'API backend
REACT_APP_API_URL=https://votre-domaine.com
```

**⚠️ IMPORTANT:** Après modification de `.env`, redémarrez les services:
- Docker: `docker-compose restart`
- Systemd: `sudo systemctl restart dashboard-backend`
- Nginx: `sudo systemctl reload nginx`

---

## Tests Post-Déploiement

### 1. Vérifier le Backend

```bash
# Test de santé
curl https://votre-domaine.com/api/auth/check

# Devrait retourner 401 (non authentifié) ou 200 (authentifié)
```

### 2. Vérifier le Frontend

```bash
# Ouvrir dans le navigateur
https://votre-domaine.com
```

### 3. Tester la Connexion

1. Aller sur la page de login
2. Se connecter avec vos identifiants
3. Vérifier que le dashboard charge
4. Tester la fonctionnalité de prédiction

### 4. Vérifier les Logs

```bash
# Backend (Docker)
docker-compose logs -f backend

# Backend (Systemd)
sudo journalctl -u dashboard-backend -f

# Nginx
sudo tail -f /var/log/nginx/dashboard-access.log
sudo tail -f /var/log/nginx/dashboard-error.log
```

---

## Dépannage

### Le backend ne démarre pas

**Vérifier les logs:**
```bash
# Docker
docker-compose logs backend

# Systemd
sudo journalctl -u dashboard-backend -n 50
```

**Problèmes courants:**
- Port 5000 déjà utilisé: `sudo lsof -i :5000`
- Permissions: `sudo chown -R www-data:www-data /chemin/vers/projet`
- Variables d'environnement manquantes: Vérifiez `.env`

### Le frontend ne charge pas

**Vérifier:**
1. Le build existe: `ls -la backend/build`
2. Nginx sert les bons fichiers: Vérifiez `root` dans la config Nginx
3. Les permissions: `sudo chown -R www-data:www-data backend/build`

### Erreurs CORS

**Vérifier:**
1. `CORS_ORIGINS` dans `backend/.env` inclut votre domaine
2. HTTPS est activé (requis pour SameSite=None)
3. Les headers sont corrects dans les requêtes

### Erreurs 401 (Non autorisé)

**Vérifier:**
1. Le token est bien stocké dans localStorage
2. Le backend reçoit le token dans les headers
3. Le SECRET_KEY est le même entre les redémarrages

### Le modèle de prédiction ne fonctionne pas

**Vérifier:**
1. Le fichier `my_model_final.pkl` existe dans `backend/`
2. Les permissions: `chmod 644 backend/my_model_final.pkl`
3. Les logs pour les erreurs de chargement du modèle

---

## Commandes Utiles

### Docker

```bash
# Démarrer
docker-compose up -d

# Arrêter
docker-compose down

# Rebuild
docker-compose up -d --build

# Logs
docker-compose logs -f

# Redémarrer un service
docker-compose restart backend
```

### Systemd

```bash
# Démarrer
sudo systemctl start dashboard-backend

# Arrêter
sudo systemctl stop dashboard-backend

# Redémarrer
sudo systemctl restart dashboard-backend

# Statut
sudo systemctl status dashboard-backend

# Logs
sudo journalctl -u dashboard-backend -f
```

### Nginx

```bash
# Tester la configuration
sudo nginx -t

# Recharger
sudo systemctl reload nginx

# Redémarrer
sudo systemctl restart nginx

# Logs
sudo tail -f /var/log/nginx/dashboard-error.log
```

---

## Sécurité en Production

1. ✅ **Changez le SECRET_KEY** - Utilisez une clé aléatoire forte
2. ✅ **Activez HTTPS** - Obligatoire pour les cookies sécurisés
3. ✅ **Limitez CORS** - Ne mettez pas `*` en production
4. ✅ **Firewall** - Bloquez les ports inutiles (UFW recommandé)
5. ✅ **Mises à jour** - Maintenez les dépendances à jour
6. ✅ **Backups** - Sauvegardez régulièrement le modèle et la base de données

---

## Support

Pour toute question ou problème:
1. Consultez les logs
2. Vérifiez la configuration
3. Consultez ce guide de dépannage
4. Contactez l'équipe de développement

---

**Bon déploiement! 🚀**

