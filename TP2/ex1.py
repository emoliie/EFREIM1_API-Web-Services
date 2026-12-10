# Exercice 1 : première requête GET
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# 1. Première requête : on regarde le code et le type renvoyé par .json()
reponse = requests.get(f"{BASE_URL}/users/1")
print(reponse.status_code)
print(type(reponse.json()))  # <class 'dict'> : le JSON devient un dictionnaire Python

# 2. Nom, e-mail et ville de l'utilisateur n°1
user = reponse.json()
print(user["name"], "-", user["email"], "-", user["address"]["city"])


# 3. Fonction qui renvoie le dictionnaire d'un utilisateur
def get_user(user_id):
    return requests.get(f"{BASE_URL}/users/{user_id}").json()


print(get_user(2)["name"])

# 4. Tous les utilisateurs, une ligne chacun : [id] Nom - entreprise
users = requests.get(f"{BASE_URL}/users").json()  # ici .json() renvoie une liste de dict
for u in users:
    print(f"[{u['id']}] {u['name']} - {u['company']['name']}")
