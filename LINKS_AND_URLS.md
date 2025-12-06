# 🔗 Liens et URLs de l'Application

## 📍 URLs de Déploiement

### En Développement Local

- **Frontend:** http://localhost:3000
- **Backend API:** http://127.0.0.1:5000
- **Backend avec Frontend:** http://127.0.0.1:5000

### En Production (après déploiement)

- **Application Complète:** https://votre-domaine.com
- **Backend API:** https://votre-domaine.com/api
- **Health Check:** https://votre-domaine.com/api/auth/check

## 🛣️ Routes de l'Application

### Frontend Routes

- `/` - Page de Login
- `/dashboard` - Tableau de bord Power BI
- `/prediction` - Page de prédiction du recouvrement

### Backend API Endpoints

- `POST /api/login` - Connexion (avec email/mot de passe)
- `POST /api/login-simple` - Connexion simplifiée (avec username)
- `POST /api/predict` - Prédiction du recouvrement
- `GET /api/auth/check` - Vérification de l'authentification
- `POST /api/logout` - Déconnexion

## 🔧 Configuration des URLs

### Frontend (.env)

```env
REACT_APP_API_URL=https://votre-domaine.com
```

**En développement:**
```env
REACT_APP_API_URL=http://127.0.0.1:5000
```

**En production:**
```env
REACT_APP_API_URL=https://votre-domaine.com
```

### Backend (.env)

```env
CORS_ORIGINS=https://votre-domaine.com,https://www.votre-domaine.com
```

**En développement:**
```env
CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

## 🌐 Accès après Déploiement

### Avec Docker

```bash
# L'application est accessible sur:
http://localhost          # Si nginx est configuré
http://localhost:5000     # Backend directement
```

### Avec Déploiement Manuel

```bash
# Si Nginx est configuré:
https://votre-domaine.com

# Si seulement Gunicorn:
http://votre-domaine.com:5000
```

## 📝 Vérification des Liens

### Tester le Backend

```bash
# Health check
curl http://localhost:5000/api/auth/check

# Devrait retourner 401 (non authentifié) ou 200 (authentifié)
```

### Tester le Frontend

1. Ouvrez votre navigateur
2. Allez sur: `http://localhost:3000` (dev) ou `https://votre-domaine.com` (prod)
3. Vous devriez voir la page de login

## 🔗 Liens Importants dans le Code

### Frontend - Services API
- **Fichier:** `frontend/src/services/api.ts`
- **Base URL:** Configuré via `REACT_APP_API_URL`

### Backend - Routes
- **Fichier:** `backend/app.py`
- **Port par défaut:** 5000
- **Routes API:** Toutes commencent par `/api`

## 📚 Documentation

- **Guide de déploiement complet:** `DEPLOY.md`
- **Déploiement rapide:** `QUICK_DEPLOY.md`
- **Checklist:** `DEPLOYMENT_CHECKLIST.md`

## ⚠️ Notes Importantes

1. **HTTPS obligatoire en production** pour les cookies sécurisés
2. **CORS_ORIGINS** doit inclure votre domaine exact
3. **REACT_APP_API_URL** doit pointer vers votre backend
4. Après modification des `.env`, redémarrez les services

## 🧪 Test Rapide

```bash
# 1. Vérifier que le backend répond
curl http://localhost:5000/api/auth/check

# 2. Ouvrir le frontend dans le navigateur
# http://localhost:3000 (dev) ou https://votre-domaine.com (prod)

# 3. Tester la connexion
# Utilisez les identifiants de test
```

---

**Besoin d'aide?** Consultez `DEPLOY.md` pour plus de détails.

