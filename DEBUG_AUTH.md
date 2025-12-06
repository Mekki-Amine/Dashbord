# Guide de débogage de l'authentification

## Problème
Le login réussit (200) mais les requêtes suivantes échouent avec 401.

## Étapes de débogage

### 1. Vérifier que le serveur a été redémarré
- **IMPORTANT** : Le serveur Flask doit être **complètement arrêté et redémarré** pour charger le nouveau code
- Vérifier que vous voyez les logs de démarrage avec les nouveaux messages

### 2. Tester le login et vérifier la réponse
1. Ouvrir la console du navigateur (F12)
2. Se connecter
3. Vérifier dans la console :
   - `🔍 Login - Response data:` - doit contenir `token`
   - `🔍 Login - Token received:` - doit afficher le token
   - `🔍 Login - Token stored in localStorage` - doit apparaître

### 3. Vérifier que le token est stocké
Dans la console du navigateur, exécuter :
```javascript
localStorage.getItem('auth_token')
```
Cela doit retourner le token (une longue chaîne de caractères).

### 4. Tester l'endpoint de debug
Dans la console du navigateur, exécuter :
```javascript
fetch('http://127.0.0.1:5000/api/debug/test-token', {
  headers: {
    'Authorization': 'Bearer ' + localStorage.getItem('auth_token')
  }
}).then(r => r.json()).then(console.log)
```

### 5. Vérifier les logs du serveur
Après avoir fait une requête à `/api/predict`, vous devriez voir dans les logs du serveur :
- `🔒 require_auth - Checking authentication for predict`
- `🔍🔍🔍 is_authenticated - Authorization header:`
- `🔍 validate_token - Token lookup:`

Si ces logs n'apparaissent **PAS**, le serveur n'a pas été redémarré avec le nouveau code.

### 6. Vérifier la réponse du login
Dans la console du navigateur, après le login, vérifier :
```javascript
// Vérifier la réponse complète
// Le token doit être dans response.data.token
```

## Solutions possibles

### Si le token n'est pas dans la réponse du login
- Vérifier que le serveur a été redémarré
- Vérifier les logs du serveur lors du login pour voir si le token est généré

### Si le token est dans la réponse mais pas stocké
- Vérifier la console du navigateur pour les erreurs
- Vérifier que `localStorage` est disponible

### Si le token est stocké mais pas envoyé
- Vérifier que l'intercepteur axios fonctionne
- Vérifier les logs `🔍 API Request` dans la console

### Si le token est envoyé mais pas reçu
- Vérifier les logs du serveur
- Vérifier la configuration CORS
- Tester l'endpoint `/api/debug/test-token`

## Test rapide
1. Redémarrer le serveur Flask
2. Ouvrir la console du navigateur (F12)
3. Se connecter
4. Vérifier les logs dans la console ET dans le serveur
5. Partager tous les logs (console + serveur)

