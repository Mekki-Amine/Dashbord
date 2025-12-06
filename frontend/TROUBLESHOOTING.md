# Guide de Dépannage

## ⚠️ Warnings React Router

### Problème
Vous voyez des warnings comme :
```
⚠️ React Router Future Flag Warning: React Router will begin wrapping state updates in `React.startTransition` in v7...
⚠️ React Router Future Flag Warning: Relative route resolution within Splat routes is changing in v7...
```

### Solution
Ces warnings sont **normaux** et **n'affectent pas** le fonctionnement de l'application. Ils sont informatifs et vous préparent à la migration vers React Router v7.

**Les future flags ont déjà été configurés** dans `App.tsx` :
```typescript
<Router
    future={{
        v7_startTransition: true,
        v7_relativeSplatPath: true,
    }}
>
```

Ces warnings peuvent être **ignorés en toute sécurité**. Ils disparaîtront lors de la mise à jour vers React Router v7.

## 🔐 Erreurs de Login

### Problème
Messages d'erreur "Nom d'utilisateur ou mot de passe incorrect" qui apparaissent dans la console.

### Solution
Ces messages sont **normaux** lorsqu'un utilisateur essaie de se connecter avec de mauvais identifiants. Ils sont gérés correctement dans l'interface utilisateur.

Pour vous connecter, utilisez :
- **Email** : `amine@sesame.tn`
- **Mot de passe** : `amine`

## 🌐 Erreurs de Connexion au Backend

### Problème
"Impossible de se connecter au serveur"

### Solution
1. Vérifiez que le backend est démarré :
   ```bash
   cd backend
   python app.py
   ```

2. Vérifiez que le backend écoute sur `http://127.0.0.1:5000`

3. Vérifiez le fichier `.env` dans `frontend/` :
   ```env
   REACT_APP_API_URL=http://127.0.0.1:5000
   ```

## 📝 Logs de Développement

Les logs dans la console de développement sont **normaux** et aident au débogage. Ils n'apparaîtront pas en production.

Pour réduire le bruit dans la console :
- Les warnings React Router peuvent être ignorés
- Les erreurs de login sont attendues lors de tentatives échouées
- Les logs "web-vitals" sont des métriques de performance

## ✅ Vérification Rapide

1. **Backend fonctionne** : Accédez à `http://127.0.0.1:5000/api/auth/check`
2. **Frontend fonctionne** : L'application se charge sans erreurs bloquantes
3. **Login fonctionne** : Vous pouvez vous connecter avec les identifiants corrects

Si tout cela fonctionne, l'application est opérationnelle ! 🎉

