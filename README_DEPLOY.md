# 📦 Guide de Déploiement - Dashboard Power BI

## 🎯 Vue d'ensemble

Ce projet contient:
- **Backend:** Flask (Python) avec API REST
- **Frontend:** React + TypeScript avec Tailwind CSS
- **ML Model:** Modèle de prédiction (my_model_final.pkl)

## 🚀 Déploiement Rapide

### Méthode Recommandée: Docker

```bash
# 1. Configurer les fichiers .env
cp backend/env.example backend/.env
cp frontend/env.example frontend/.env

# 2. Éditer les fichiers .env (voir ci-dessous)

# 3. Déployer
docker-compose up -d --build
```

## 📝 Configuration Requise

### Backend (.env)

```env
FLASK_ENV=production
SECRET_KEY=<générez-une-clé-aléatoire>
CORS_ORIGINS=https://votre-domaine.com
```

### Frontend (.env)

```env
REACT_APP_API_URL=https://votre-domaine.com
```

## 📖 Documentation Complète

- **Guide complet:** `DEPLOY.md`
- **Déploiement rapide:** `QUICK_DEPLOY.md`
- **Guide original:** `DEPLOYMENT_GUIDE.md`

## 🛠️ Options de Déploiement

1. **Docker** (Recommandé) - Voir `QUICK_DEPLOY.md`
2. **Manuel avec Gunicorn + Nginx** - Voir `DEPLOY.md`
3. **VPS/Serveur Dédié** - Voir `DEPLOY.md`

## ✅ Checklist de Déploiement

- [ ] SECRET_KEY changé dans `backend/.env`
- [ ] CORS_ORIGINS configuré dans `backend/.env`
- [ ] REACT_APP_API_URL configuré dans `frontend/.env`
- [ ] Build du frontend réussi
- [ ] Backend démarre correctement
- [ ] HTTPS configuré (en production)
- [ ] Certificat SSL installé (en production)

## 🔒 Sécurité

- ✅ Changez toujours le SECRET_KEY en production
- ✅ Utilisez HTTPS en production
- ✅ Limitez CORS_ORIGINS (ne mettez pas `*`)
- ✅ Maintenez les dépendances à jour

## 📞 Support

Consultez `DEPLOY.md` pour:
- Configuration détaillée
- Dépannage
- Commandes utiles

