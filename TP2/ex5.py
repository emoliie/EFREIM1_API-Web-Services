# Exercice 5 : gérer les erreurs
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2  # 4. délai maximal pour toutes les requêtes

# 1. Ressource absente
reponse = requests.get(f"{BASE_URL}/users/999", timeout=TIMEOUT)
print("/users/999 :", reponse.status_code, reponse.json())  # 404 et un dictionnaire vide {}


# 2. get_user renvoie None si l'utilisateur n'existe pas
def get_user(user_id):
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=TIMEOUT)
        reponse.raise_for_status()  # lève HTTPError si le code est 4xx ou 5xx
        return reponse.json()
    except requests.exceptions.HTTPError:
        print(f"L'utilisateur {user_id} n'existe pas.")
        return None


print(get_user(1)["name"])
print(get_user(999))

# 3. Panne réseau : adresse inexistante
try:
    requests.get("https://jsonplaceholder.invalid/users", timeout=TIMEOUT)
except requests.exceptions.ConnectionError:
    print("Serveur injoignable.")

# 4. Réponse trop lente : on simule avec un délai minuscule
try:
    requests.get(f"{BASE_URL}/users", timeout=0.001)
except requests.exceptions.Timeout:
    print("Le serveur a mis trop de temps à répondre.")


# 5. Réessaie en cas d'erreur réseau ou de code 5xx, avec une attente de 1 s, 2 s, 4 s.
#    Pas de nouvel essai sur une erreur 4xx (404...).
def appel_api(url, tentatives=3):
    attente = 1
    for essai in range(1, tentatives + 1):
        try:
            reponse = requests.get(url, timeout=TIMEOUT)
            if reponse.status_code < 500:
                reponse.raise_for_status()  # 404 : on s'arrête tout de suite
                return reponse.json()
            print(f"Essai {essai} : erreur serveur {reponse.status_code}")
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as e:
            print(f"Essai {essai} : erreur réseau ({type(e).__name__})")
        except requests.exceptions.HTTPError as e:
            print(f"Erreur {e.response.status_code}, pas de nouvel essai.")
            return None
        if essai < tentatives:
            time.sleep(attente)
            attente *= 2
    print("Échec après", tentatives, "tentatives.")
    return None


print(len(appel_api(f"{BASE_URL}/users")), "utilisateurs")
appel_api(f"{BASE_URL}/users/999")                 # 404 : un seul essai
appel_api("https://jsonplaceholder.invalid/users")  # erreur réseau : 3 essais

# Tableau du rendu :
# | Situation             | Exception ou code                       | Réaction du script                         |
# |-----------------------|-----------------------------------------|--------------------------------------------|
# | Ressource introuvable | 404 -> HTTPError (raise_for_status)     | Message clair, renvoie None, pas de retry  |
# | Serveur injoignable   | requests.exceptions.ConnectionError     | Message, nouvel essai après 1 s, 2 s       |
# | Réponse trop lente    | requests.exceptions.Timeout (timeout=2) | Message, nouvel essai après 1 s, 2 s       |
# | Erreur serveur        | Code 5xx (500, 502, 503...)             | Message, nouvel essai après 1 s, 2 s       |
