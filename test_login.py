#!/usr/bin/env python3
"""
Script de test pour vérifier que le login retourne bien le token
"""
import requests
import json

BASE_URL = "http://127.0.0.1:5000"

def test_login():
    """Test le login et vérifie que le token est dans la réponse"""
    print("="*80)
    print("TEST DU LOGIN")
    print("="*80)
    
    # Test du login
    login_data = {
        "username": "amine@sesame.tn",
        "password": "amine"
    }
    
    print(f"\n📤 Envoi de la requête POST à {BASE_URL}/api/login-simple")
    print(f"📤 Données: {login_data}")
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/login-simple",
            json=login_data,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"\n📥 Status code: {response.status_code}")
        print(f"📥 Headers: {dict(response.headers)}")
        
        try:
            data = response.json()
            print(f"📥 Response JSON: {json.dumps(data, indent=2)}")
            
            if 'token' in data:
                token = data['token']
                print(f"\n✅✅✅ TOKEN TROUVÉ DANS LA RÉPONSE ✅✅✅")
                print(f"✅ Token: {token[:50]}...")
                print(f"✅ Token length: {len(token)}")
            else:
                print(f"\n❌❌❌ TOKEN NON TROUVÉ DANS LA RÉPONSE ❌❌❌")
                print(f"❌ Clés disponibles: {list(data.keys())}")
                
        except Exception as e:
            print(f"\n❌ Erreur lors du parsing JSON: {e}")
            print(f"📥 Response text: {response.text[:500]}")
            
    except Exception as e:
        print(f"\n❌ Erreur lors de la requête: {e}")
    
    print("\n" + "="*80)

if __name__ == "__main__":
    test_login()

