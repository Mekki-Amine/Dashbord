# ✅ Checklist de Déploiement

Utilisez cette checklist pour vous assurer que tout est correctement configuré avant et après le déploiement.

## 📋 Pré-déploiement

### Configuration Backend
- [ ] Fichier `backend/.env` créé depuis `backend/env.example`
- [ ] `SECRET_KEY` changé (ne pas utiliser la valeur par défaut)
- [ ] `CORS_ORIGINS` configuré avec vos domaines (pas `*`)
- [ ] `FLASK_ENV=production` défini
- [ ] Fichier `my_model_final.pkl` présent dans `backend/`

### Configuration Frontend
- [ ] Fichier `frontend/.env` créé depuis `frontend/env.example`
- [ ] `REACT_APP_API_URL` configuré avec l'URL de production
- [ ] Build du frontend réussi (`npm run build`)
- [ ] Dossier `frontend/build` créé et contient les fichiers

### Infrastructure
- [ ] Docker et Docker Compose installés (si utilisation Docker)
- [ ] Python 3.8+ installé (si déploiement manuel)
- [ ] Node.js 16+ et npm installés (si déploiement manuel)
- [ ] Nginx installé et configuré (si déploiement manuel)
- [ ] Certificat SSL obtenu (Let's Encrypt recommandé)
- [ ] Ports 80 et 443 ouverts dans le firewall

## 🚀 Déploiement

### Docker
- [ ] `docker-compose build` exécuté avec succès
- [ ] `docker-compose up -d` exécuté
- [ ] Conteneurs démarrés (`docker-compose ps`)
- [ ] Logs sans erreurs critiques (`docker-compose logs`)

### Manuel
- [ ] Environnement virtuel Python créé et activé
- [ ] Dépendances Python installées (`pip install -r requirements.txt`)
- [ ] Service systemd créé et activé (si applicable)
- [ ] Nginx configuré et redémarré
- [ ] Gunicorn démarré et fonctionne

## ✅ Post-déploiement

### Tests Fonctionnels
- [ ] Backend répond: `curl https://votre-domaine.com/api/auth/check`
- [ ] Frontend charge: `https://votre-domaine.com`
- [ ] Page de login accessible
- [ ] Connexion fonctionne
- [ ] Dashboard charge après connexion
- [ ] Page de prédiction accessible
- [ ] Fonctionnalité de prédiction fonctionne

### Sécurité
- [ ] HTTPS activé et fonctionne
- [ ] Redirection HTTP → HTTPS configurée
- [ ] Certificat SSL valide
- [ ] Headers de sécurité configurés (X-Frame-Options, etc.)
- [ ] CORS limité aux domaines autorisés
- [ ] SECRET_KEY fort et unique

### Performance
- [ ] Temps de chargement acceptable (< 3s)
- [ ] Assets statiques en cache
- [ ] Compression Gzip activée
- [ ] Logs configurés et accessibles

### Monitoring
- [ ] Logs backend accessibles
- [ ] Logs Nginx accessibles
- [ ] Healthcheck fonctionne (si Docker)
- [ ] Service systemd surveillé (si applicable)

## 🔍 Vérifications Finales

### Backend
```bash
# Test de santé
curl https://votre-domaine.com/api/auth/check

# Devrait retourner 401 (non authentifié) ou 200 (authentifié)
```

### Frontend
- [ ] Toutes les pages chargent
- [ ] Navigation fonctionne
- [ ] Pas d'erreurs dans la console du navigateur
- [ ] API calls fonctionnent

### Logs
```bash
# Docker
docker-compose logs -f

# Systemd
sudo journalctl -u dashboard-backend -f

# Nginx
sudo tail -f /var/log/nginx/dashboard-error.log
```

## 🐛 Dépannage

Si quelque chose ne fonctionne pas:

1. **Vérifiez les logs** (voir ci-dessus)
2. **Vérifiez les variables d'environnement**
3. **Vérifiez les permissions** des fichiers
4. **Vérifiez les ports** (5000 pour backend, 80/443 pour nginx)
5. **Consultez DEPLOY.md** pour le dépannage détaillé

## 📝 Notes

- Gardez une copie de sauvegarde de `my_model_final.pkl`
- Documentez vos configurations personnalisées
- Planifiez des mises à jour régulières
- Surveillez les logs pour détecter les problèmes

---

**Date de déploiement:** _______________
**Déployé par:** _______________
**Environnement:** _______________ (production/staging)

