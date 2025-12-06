#!/usr/bin/env python3
"""
Script pour vérifier si le serveur Flask utilise le nouveau code avec token
"""
import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def check_server():
    """Vérifie si le serveur retourne le token"""
    print("="*80)
    print("VÉRIFICATION DU SERVEUR")
    print("="*80)
    
    # Test du login
    login_data = {
        "username": "amine@sesame.tn",
        "password": "amine"
    }
    
    print(f"\n📤 Test du login à {BASE_URL}/api/login-simple")
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/login-simple",
            json=login_data,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"📥 Status code: {response.status_code}")
        
        try:
            data = response.json()
            print(f"📥 Response JSON: {json.dumps(data, indent=2)}")
            
            if 'token' in data:
                print(f"\n✅✅✅ SERVEUR OK - Le token est dans la réponse ✅✅✅")
                print(f"✅ Le serveur utilise le nouveau code")
                return True
            else:
                print(f"\n❌❌❌ SERVEUR PROBLÈME - Le token N'EST PAS dans la réponse ❌❌❌")
                print(f"❌ Le serveur utilise l'ANCIEN code")
                print(f"❌ Clés disponibles: {list(data.keys())}")
                print(f"\n🔧 SOLUTION: Redémarrer le serveur Flask avec:")
                print(f"   1. Arrêter le serveur (Ctrl+C)")
                print(f"   2. cd backend")
                print(f"   3. python app.py")
                return False
                
        except Exception as e:
            print(f"\n❌ Erreur lors du parsing JSON: {e}")
            print(f"📥 Response text: {response.text[:500]}")
            return False
            
    except Exception as e:
        print(f"\n❌ Erreur lors de la requête: {e}")
        print(f"❌ Le serveur Flask n'est peut-être pas démarré")
        return False
    
    print("\n" + "="*80)

if __name__ == "__main__":
    check_server()

