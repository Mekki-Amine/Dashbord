# Guide de Débogage de la Connexion

## 🔍 Vérification des Identifiants

Les identifiants par défaut sont :
- **Email/Username** : `amine@sesame.tn`
- **Mot de passe** : `amine`

## 🧪 Test de la Connexion

### Option 1: Tester avec le script Python

1. Assurez-vous que le backend est démarré :
   ```bash
   cd backend
   python app.py
   ```

2. Dans un autre terminal, exécutez le script de test :
   ```bash
   cd backend
   python test_login.py
   ```

### Option 2: Tester avec curl

```bash
curl -X POST http://127.0.0.1:5000/login \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"amine@sesame.tn\",\"password\":\"amine\"}" \
  -c cookies.txt
```

### Option 3: Vérifier les logs du backend

Quand vous essayez de vous connecter, regardez les logs du backend. Vous devriez voir :
- `Login attempt - Username received: '...'`
- `Username match: True/False`
- `Password check result: True/False`

## 🔧 Problèmes Courants

### 1. Le backend ne répond pas
**Symptôme** : Erreur "Impossible de se connecter au serveur"

**Solution** :
```bash
cd backend
python app.py
```

Vérifiez que le serveur démarre sur `http://127.0.0.1:5000`

### 2. Mauvais identifiants
**Symptôme** : "Nom d'utilisateur ou mot de passe incorrect"

**Vérification** :
- Email exact : `amine@sesame.tn` (sans espaces)
- Mot de passe exact : `amine` (minuscules, sans espaces)

### 3. Problème de CORS
**Symptôme** : Erreur CORS dans la console du navigateur

**Solution** : Vérifiez que le backend accepte les requêtes depuis le frontend

### 4. Problème de session
**Symptôme** : Connexion réussie mais redirection vers login

**Solution** : Vérifiez que les cookies sont activés dans le navigateur

## 📝 Logs de Débogage

Les logs ajoutés dans `app.py` vous montreront :
- Le username reçu
- Si le username correspond
- Si le mot de passe est correct

Regardez les logs du terminal où le backend tourne pour voir ces informations.

## ✅ Vérification Rapide

1. **Backend fonctionne** ?
   ```bash
   curl http://127.0.0.1:5000/api/auth/check
   ```

2. **Login fonctionne** ?
   ```bash
   python test_login.py
   ```

3. **Frontend connecté** ?
   - Vérifiez que `REACT_APP_API_URL=http://127.0.0.1:5000` dans `.env`

