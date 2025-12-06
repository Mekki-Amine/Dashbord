# Guide de Démarrage du Backend

## 🚀 Démarrage Rapide

### Option 1: Utiliser le script batch
```bash
cd backend
start.bat
```

### Option 2: Lancer manuellement
```bash
cd backend
python app.py
```

### Option 3: En arrière-plan (Windows)
```bash
cd backend
start /B python app.py
```

## ✅ Vérification

Le serveur démarre sur `http://127.0.0.1:5000` par défaut.

Vous pouvez tester avec:
- `http://127.0.0.1:5000/api/auth/check` - Vérifier l'authentification
- `http://127.0.0.1:5000/login` - Endpoint de login

## 🔧 Configuration (Optionnel)

Pour une configuration personnalisée, créez un fichier `.env` dans le dossier `backend/`:

```env
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
CORS_ORIGINS=http://localhost:3000
USERNAME=amine@sesame.tn
PASSWORD=amine
PORT=5000
```

**Note:** Le serveur fonctionne avec les valeurs par défaut même sans fichier `.env`.

## 📦 Installation des Dépendances

Si vous avez des erreurs de modules manquants:

```bash
cd backend
pip install -r requirements.txt
```

## 🐛 Dépannage

### Module 'dotenv' non trouvé
```bash
pip install python-dotenv
```

### Le serveur ne démarre pas
1. Vérifiez que Python est installé: `python --version`
2. Vérifiez que tous les modules sont installés: `pip install -r requirements.txt`
3. Vérifiez que le fichier `my_model_final.pkl` existe dans le dossier backend

### Le port 5000 est déjà utilisé
Changez le port dans le fichier `.env`:
```env
PORT=5001
```

Ou modifiez directement dans `app.py` ligne 165.

