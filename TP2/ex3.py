# Exercice 3 : combiner plusieurs ressources
# Version optimisée : chaque route est appelée une seule fois.
# Nombre total de requêtes HTTP envoyées : 3 (/users, /posts, /comments).
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# On récupère tout une fois, puis on relie les données en Python (comme une jointure)
users = requests.get(f"{BASE_URL}/users").json()
posts = requests.get(f"{BASE_URL}/posts").json()
comments = requests.get(f"{BASE_URL}/comments").json()

users_par_id = {u["id"]: u for u in users}
posts_par_id = {p["id"]: p for p in posts}


# 1. Titre, auteur et nombre de commentaires d'un article
def afficher_article(post_id):
    post = posts_par_id[post_id]
    auteur = users_par_id[post["userId"]]["name"]
    nb_comments = sum(1 for c in comments if c["postId"] == post_id)
    print(f"Titre   : {post['title']}")
    print(f"Auteur  : {auteur}")
    print(f"Comment.: {nb_comments}")


afficher_article(1)

# 2. Utilisateur dont les articles ont reçu le plus de commentaires
total_par_user = {}
for c in comments:
    auteur_id = posts_par_id[c["postId"]]["userId"]
    total_par_user[auteur_id] = total_par_user.get(auteur_id, 0) + 1
meilleur = max(total_par_user, key=total_par_user.get)
print(f"\nPlus commenté : {users_par_id[meilleur]['name']} ({total_par_user[meilleur]} commentaires)")
# Remarque : chaque article a 5 commentaires et chaque utilisateur 10 articles,
# donc tous sont à égalité (50) ; max() renvoie le premier.

# 3. Domaines des e-mails des commentateurs des articles de l'utilisateur 1
posts_user1 = {p["id"] for p in posts if p["userId"] == 1}
domaines = sorted({c["email"].split("@")[1] for c in comments if c["postId"] in posts_user1})
print("\nDomaines des commentateurs de l'utilisateur 1 :")
for d in domaines:
    print(" ", d)
