# Guide de Déploiement - Dashboard Power BI

Ce guide vous aidera à déployer le backend Flask et le frontend React sur un serveur de production.

## 📋 Prérequis

- Python 3.8+ installé
- Node.js 16+ et npm installés
- Serveur web (Nginx recommandé)
- Certificat SSL (pour HTTPS en production)

## 🚀 Option 1: Déploiement avec Gunicorn + Nginx

### Étape 1: Préparer le Backend

1. **Installer les dépendances Python:**
```bash
cd backend
pip install -r requirements.txt
```

2. **Créer un fichier `.env` dans le dossier `backend/`:**
```env
FLASK_ENV=production
SECRET_KEY=votre-cle-secrete-tres-longue-et-aleatoire
CORS_ORIGINS=https://votre-domaine.com,https://www.votre-domaine.com
```

3. **Tester le serveur localement:**
```bash
cd backend
gunicorn -w 4 -b 127.0.0.1:5000 wsgi:app
```

### Étape 2: Build le Frontend

1. **Créer un fichier `.env` dans le dossier `frontend/`:**
```env
REACT_APP_API_URL=https://api.votre-domaine.com
```

2. **Build le frontend:**
```bash
cd frontend
npm install
npm run build
```

3. **Copier le build dans le backend:**
```bash
# Le backend sert déjà les fichiers statiques depuis ../build
# Assurez-vous que le dossier build est bien dans le bon endroit
```

### Étape 3: Configuration Nginx

Créez un fichier de configuration Nginx `/etc/nginx/sites-available/dashboard`:

```nginx
# Redirection HTTP vers HTTPS
server {
    listen 80;
    server_name votre-domaine.com www.votre-domaine.com;
    return 301 https://$server_name$request_uri;
}

# Configuration HTTPS
server {
    listen 443 ssl http2;
    server_name votre-domaine.com www.votre-domaine.com;

    ssl_certificate /chemin/vers/votre/certificat.crt;
    ssl_certificate_key /chemin/vers/votre/cle.privee;

    # Configuration SSL recommandée
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    # Root pour servir les fichiers statiques du frontend
    root /chemin/vers/votre/projet/frontend/build;
    index index.html;

    # API Backend - Proxy vers Gunicorn
    location /api {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Forwarded-Host $host;
        proxy_set_header X-Forwarded-Port $server_port;
    }

    # Fichiers statiques du frontend
    location / {
        try_files $uri $uri/ /index.html;
    }

    # Cache pour les assets statiques
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2|ttf|eot)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
}
```

Activez la configuration:
```bash
sudo ln -s /etc/nginx/sites-available/dashboard /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### Étape 4: Créer un Service Systemd pour Gunicorn

Créez `/etc/systemd/system/dashboard-backend.service`:

```ini
[Unit]
Description=Dashboard Power BI Backend
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/chemin/vers/votre/projet/backend
Environment="PATH=/chemin/vers/votre/venv/bin"
Environment="FLASK_ENV=production"
ExecStart=/chemin/vers/votre/venv/bin/gunicorn -w 4 -b 127.0.0.1:5000 wsgi:app
Restart=always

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

## 🐳 Option 2: Déploiement avec Docker

### Étape 1: Créer les Dockerfiles

Voir les fichiers `Dockerfile` et `docker-compose.yml` dans le projet.

### Étape 2: Build et Déployer

```bash
docker-compose up -d --build
```

## ☁️ Option 3: Déploiement sur des Services Cloud

### Heroku

1. **Backend:**
```bash
cd backend
heroku create votre-app-backend
heroku config:set FLASK_ENV=production
heroku config:set SECRET_KEY=votre-cle-secrete
git push heroku main
```

2. **Frontend:**
```bash
cd frontend
heroku create votre-app-frontend --buildpack https://github.com/mars/create-react-app-buildpack.git
git push heroku main
```

### AWS / DigitalOcean / VPS

Suivez l'Option 1 avec les adaptations nécessaires pour votre plateforme.

## 🔒 Sécurité en Production

1. **Changez le SECRET_KEY** - Utilisez une clé aléatoire forte
2. **Activez HTTPS** - Obligatoire pour les cookies sécurisés
3. **Configurez CORS** - Limitez les origines autorisées
4. **Firewall** - Bloquez les ports inutiles
5. **Mises à jour** - Maintenez les dépendances à jour

## 📝 Variables d'Environnement

### Backend (.env)
- `FLASK_ENV=production`
- `SECRET_KEY=<clé-secrète-forte>`
- `CORS_ORIGINS=https://votre-domaine.com`

### Frontend (.env)
- `REACT_APP_API_URL=https://api.votre-domaine.com`

## 🧪 Tests Post-Déploiement

1. Vérifiez que le backend répond: `curl https://api.votre-domaine.com/api/auth/check`
2. Vérifiez que le frontend charge: Ouvrez `https://votre-domaine.com`
3. Testez la connexion et la prédiction

## 🐛 Dépannage

### Le backend ne démarre pas
- Vérifiez les logs: `sudo journalctl -u dashboard-backend -f`
- Vérifiez que le port 5000 n'est pas utilisé
- Vérifiez les permissions des fichiers

### Le frontend ne charge pas
- Vérifiez que le build a réussi
- Vérifiez les logs Nginx: `sudo tail -f /var/log/nginx/error.log`
- Vérifiez que REACT_APP_API_URL est correct

### Erreurs CORS
- Vérifiez que CORS_ORIGINS inclut votre domaine
- Vérifiez que HTTPS est activé
- Vérifiez les headers dans les requêtes

## 📞 Support

Pour toute question, consultez les logs ou contactez l'équipe de développement.

