#!/usr/bin/env python3
"""
Script pour vérifier si le serveur Flask retourne le token
"""
import requests
import json
import sys

BASE_URL = "http://127.0.0.1:5000"

def main():
    print("="*80)
    print("VÉRIFICATION DU SERVEUR FLASK")
    print("="*80)
    print()
    
    # Test 1: Vérifier que le serveur répond
    print("Test 1: Vérification que le serveur répond...")
    try:
        response = requests.get(f"{BASE_URL}/api/debug/test-token", timeout=5)
        if response.status_code == 200:
            print("✅ Le serveur répond")
        else:
            print(f"❌ Le serveur répond avec le code {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ ERREUR: Le serveur Flask n'est pas démarré!")
        print("   Démarrez le serveur avec: cd backend && python app.py")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Erreur: {e}")
        sys.exit(1)
    
    print()
    
    # Test 2: Tester le login et vérifier le token
    print("Test 2: Test du login et vérification du token...")
    login_data = {
        "username": "amine@sesame.tn",
        "password": "amine"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/login-simple",
            json=login_data,
            headers={"Content-Type": "application/json"},
            timeout=5
        )
        
        print(f"   Status code: {response.status_code}")
        
        if response.status_code == 200:
            try:
                data = response.json()
                print(f"   Réponse JSON: {json.dumps(data, indent=2)}")
                
                if 'token' in data:
                    token = data['token']
                    print()
                    print("="*80)
                    print("✅✅✅ SUCCÈS - LE SERVEUR RETOURNE LE TOKEN ✅✅✅")
                    print("="*80)
                    print(f"Token: {token[:50]}...")
                    print(f"Longueur: {len(token)} caractères")
                    print()
                    print("Le serveur utilise le NOUVEAU code avec authentification par token.")
                    return True
                else:
                    print()
                    print("="*80)
                    print("❌❌❌ PROBLÈME - LE SERVEUR NE RETOURNE PAS LE TOKEN ❌❌❌")
                    print("="*80)
                    print()
                    print("Le serveur utilise l'ANCIEN code qui ne retourne pas le token.")
                    print()
                    print("SOLUTION:")
                    print("1. Arrêter le serveur Flask (Ctrl+C dans le terminal)")
                    print("2. Redémarrer: cd backend && python app.py")
                    print("3. Vérifier au démarrage: 🚀 SERVEUR DÉMARRÉ - NOUVEAU CODE VERSION 3.0")
                    print()
                    return False
            except json.JSONDecodeError:
                print(f"❌ Erreur: La réponse n'est pas du JSON valide")
                print(f"   Réponse: {response.text[:200]}")
                return False
        else:
            print(f"❌ Erreur: Le serveur a retourné le code {response.status_code}")
            print(f"   Réponse: {response.text[:200]}")
            return False
            
    except Exception as e:
        print(f"❌ Erreur lors du test: {e}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

