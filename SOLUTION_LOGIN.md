# Solution au Problème de Connexion

## 🔑 Identifiants de Connexion

**Email/Username** : `amine@sesame.tn`  
**Mot de passe** : `amine`

⚠️ **Important** : 
- L'email doit être exactement `amine@sesame.tn` (sans espaces)
- Le mot de passe doit être exactement `amine` (en minuscules, sans espaces)

## 🔍 Étapes de Diagnostic

### 1. Vérifier que le backend fonctionne

Ouvrez un terminal et exécutez :

```bash
cd backend
python app.py
```

Vous devriez voir quelque chose comme :
```
 * Running on http://127.0.0.1:5000
```

### 2. Tester la connexion avec le script de test

Dans un **nouveau terminal** (laissez le backend tourner), exécutez :

```bash
cd backend
pip install requests  # Si pas déjà installé
python test_login.py
```

Ce script va tester la connexion et vous dire si ça fonctionne.

### 3. Vérifier les logs du backend

Quand vous essayez de vous connecter depuis le frontend, regardez les logs dans le terminal du backend. Vous verrez :
- Le username reçu
- Si le username correspond
- Si le mot de passe est correct

## 🐛 Problèmes Courants et Solutions

### Problème 1: "Impossible de se connecter au serveur"

**Cause** : Le backend n'est pas démarré

**Solution** :
```bash
cd backend
python app.py
```

### Problème 2: "Nom d'utilisateur ou mot de passe incorrect"

**Causes possibles** :
1. Espaces dans l'email ou le mot de passe
2. Mauvaise casse (majuscules/minuscules)
3. Le backend n'a pas été redémarré après modification

**Solutions** :
1. Vérifiez que vous tapez exactement :
   - Email : `amine@sesame.tn`
   - Mot de passe : `amine`
2. Redémarrez le backend :
   ```bash
   # Arrêtez avec Ctrl+C
   python app.py
   ```

### Problème 3: Le frontend ne peut pas se connecter au backend

**Vérification** :
1. Le backend tourne sur `http://127.0.0.1:5000`
2. Le fichier `frontend/.env` contient :
   ```env
   REACT_APP_API_URL=http://127.0.0.1:5000
   ```
3. Redémarrez le frontend après modification du `.env`

## ✅ Test Rapide

1. **Démarrez le backend** :
   ```bash
   cd backend
   python app.py
   ```

2. **Dans un autre terminal, testez** :
   ```bash
   cd backend
   python test_login.py
   ```

3. **Si le test réussit**, le problème vient peut-être du frontend. Vérifiez :
   - Que le frontend est démarré
   - Que `REACT_APP_API_URL` est correct dans `.env`
   - Redémarrez le frontend

## 📝 Logs de Débogage

J'ai ajouté des logs de débogage dans le backend. Quand vous essayez de vous connecter, regardez le terminal du backend pour voir :
- Le username reçu
- Si le username correspond
- Si le mot de passe est correct

Cela vous aidera à identifier le problème exact.

## 🆘 Si Rien Ne Fonctionne

1. Vérifiez que tous les modules sont installés :
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. Vérifiez les logs du backend pour voir les erreurs exactes

3. Testez avec le script `test_login.py` pour isoler le problème

