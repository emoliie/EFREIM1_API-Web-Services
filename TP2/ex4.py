# Exercice 4 : créer, modifier, supprimer
# Rappel : JSONPlaceholder simule les écritures, rien n'est vraiment enregistré.
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
# 5. En-tête Content-Type ajouté explicitement à toutes les requêtes
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}

# 1. POST : créer un article
nouvel_article = {"title": "Mon titre", "body": "Mon contenu", "userId": 1}
reponse = requests.post(f"{BASE_URL}/posts", json=nouvel_article, headers=HEADERS)
print("POST :", reponse.status_code, "- id attribué :", reponse.json()["id"])
# On obtient 201 (Created) et non 200 (OK) : 201 indique qu'une nouvelle ressource a été créée.

# 5. Vérifier que l'en-tête est bien envoyé
print("En-tête envoyé :", reponse.request.headers["Content-Type"])

# 2. PUT (remplacement complet) puis PATCH (modification partielle), avec seulement le titre
put = requests.put(f"{BASE_URL}/posts/1", json={"title": "Nouveau titre"}, headers=HEADERS)
patch = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Nouveau titre"}, headers=HEADERS)
print("\nPUT   :", put.status_code, put.json())
print("PATCH :", patch.status_code, patch.json())
# Avec PUT, l'article est remplacé par ce qu'on envoie : "body" et "userId" disparaissent.
# Avec PATCH, seul le titre change : les autres champs sont conservés.

# 3. DELETE : supprimer l'article n°1
delete = requests.delete(f"{BASE_URL}/posts/1")
print("\nDELETE :", delete.status_code, "- corps :", delete.json())  # 200 et un corps vide {}

# 4. Le client en ligne de commande est dans blog.py
