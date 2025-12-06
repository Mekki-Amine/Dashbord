"""
Script de test pour vérifier la connexion
"""
try:
    import requests
except ImportError:
    print("⚠️  Le module 'requests' n'est pas installé.")
    print("Installez-le avec: pip install requests")
    exit(1)

import json

# URL du backend
BASE_URL = "http://127.0.0.1:5000"

def test_login():
    """Test de connexion avec les identifiants par défaut"""
    url = f"{BASE_URL}/login"
    
    # Identifiants par défaut
    credentials = {
        "username": "amine@sesame.tn",
        "password": "amine"
    }
    
    print("=" * 50)
    print("Test de connexion")
    print("=" * 50)
    print(f"URL: {url}")
    print(f"Identifiants: {credentials}")
    print()
    
    try:
        response = requests.post(
            url,
            json=credentials,
            headers={"Content-Type": "application/json"},
            timeout=5
        )
        
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"\n✅ Connexion réussie!")
            print(f"Données: {json.dumps(data, indent=2)}")
        else:
            print(f"\n❌ Échec de la connexion")
            try:
                error_data = response.json()
                print(f"Erreur: {error_data}")
            except:
                print(f"Erreur: {response.text}")
                
    except requests.exceptions.ConnectionError:
        print("\n❌ Erreur: Impossible de se connecter au serveur")
        print("Vérifiez que le backend est démarré sur http://127.0.0.1:5000")
    except Exception as e:
        print(f"\n❌ Erreur: {str(e)}")

if __name__ == "__main__":
    test_login()

