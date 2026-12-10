# Exercice 2 : paramètres de requête et filtrage
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# 1. Afficher l'URL réellement appelée
reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 3, "completed": "true"})
print("URL appelée :", reponse.url)

# 2. Tâches de l'utilisateur n°5 : terminées / non terminées
taches = requests.get(f"{BASE_URL}/todos", params={"userId": 5}).json()
terminees = sum(1 for t in taches if t["completed"])
print(f"Utilisateur 5 : {terminees} terminées, {len(taches) - terminees} non terminées")

# 3a. Une requête filtrée par utilisateur (10 appels)
debut = time.time()
print("\nMéthode a (10 requêtes) :")
for user_id in range(1, 11):
    taches = requests.get(f"{BASE_URL}/todos", params={"userId": user_id}).json()
    taux = 100 * sum(t["completed"] for t in taches) / len(taches)
    print(f"  Utilisateur {user_id} : {taux:.0f} %")
duree_a = time.time() - debut

# 3b. Une seule requête, puis regroupement en Python
debut = time.time()
print("\nMéthode b (1 requête) :")
toutes = requests.get(f"{BASE_URL}/todos").json()
groupes = {}  # userId -> liste de tâches
for t in toutes:
    groupes.setdefault(t["userId"], []).append(t)
for user_id, taches in groupes.items():
    taux = 100 * sum(t["completed"] for t in taches) / len(taches)
    print(f"  Utilisateur {user_id} : {taux:.0f} %")
duree_b = time.time() - debut

# 4. Comparaison des temps
print(f"\nMéthode a : {duree_a:.2f} s | Méthode b : {duree_b:.2f} s")
# Explication : chaque requête HTTP a un coût fixe (aller-retour réseau, attente du serveur),
# donc 10 requêtes coûtent environ 10 fois ce délai. Une seule requête paie ce coût une fois,
# et regrouper 200 tâches en Python est presque instantané.

# 5. Articles 11 à 20 : page 2, 10 articles par page
articles = requests.get(f"{BASE_URL}/posts", params={"_limit": 10, "_page": 2}).json()
print("\nArticles 11 à 20 :")
for a in articles:
    print(f"  [{a['id']}] {a['title']}")
