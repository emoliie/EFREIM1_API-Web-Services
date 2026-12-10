# Exercice 6 : rapport d'activité des utilisateurs
# 5 requêtes HTTP au total (une par route) : /users, /posts, /comments, /todos, /albums.
# Utilisation :
#   python rapport.py                    -> tous les utilisateurs, en CSV et en JSON
#   python rapport.py --user 3           -> rapport d'un seul utilisateur
#   python rapport.py --format csv       -> seulement rapport.csv (ou --format json)
import argparse
import csv
import json
import sys

import api

# Options de la ligne de commande
parser = argparse.ArgumentParser(description="Rapport d'activité des utilisateurs JSONPlaceholder")
parser.add_argument("--user", type=int, help="id d'un seul utilisateur")
parser.add_argument("--format", choices=["csv", "json"], help="un seul format d'export (par défaut : les deux)")
args = parser.parse_args()

# Récupération des données (une seule fois par route)
api.nb_requetes = 0  # remise à zéro du compteur (utile si le script est relancé dans le notebook)
try:
    users = api.appel_api("/users")
    posts = api.appel_api("/posts")
    comments = api.appel_api("/comments")
    todos = api.appel_api("/todos")
    albums = api.appel_api("/albums")
except (api.ApiInjoignable, api.requests.exceptions.HTTPError) as e:
    print("Erreur :", e)
    sys.exit(1)

# --user : on ne garde que l'utilisateur demandé
if args.user is not None:
    users = [u for u in users if u["id"] == args.user]
    if not users:
        print(f"Erreur : l'utilisateur {args.user} n'existe pas.")
        sys.exit(1)

# Pour savoir à qui appartient un commentaire : postId -> userId
auteur_du_post = {p["id"]: p["userId"] for p in posts}

# Calcul des statistiques de chaque utilisateur (aucun id écrit en dur)
lignes = []
for u in users:
    taches = [t for t in todos if t["userId"] == u["id"]]
    terminees = sum(1 for t in taches if t["completed"])
    lignes.append({
        "id": u["id"],
        "nom": u["name"],
        "ville": u["address"]["city"],
        "articles": sum(1 for p in posts if p["userId"] == u["id"]),
        "commentaires_recus": sum(1 for c in comments if auteur_du_post[c["postId"]] == u["id"]),
        "taches": len(taches),
        "taux_termine": round(100 * terminees / len(taches), 1) if taches else 0.0,
        "albums": sum(1 for a in albums if a["userId"] == u["id"]),
    })

# Tri par commentaires reçus décroissant
lignes.sort(key=lambda l: l["commentaires_recus"], reverse=True)

# Export dans le(s) format(s) demandé(s)
fichiers = []
if args.format in (None, "csv"):
    with open("rapport.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=lignes[0].keys())
        writer.writeheader()
        writer.writerows(lignes)
    fichiers.append("rapport.csv")
if args.format in (None, "json"):
    with open("rapport.json", "w", encoding="utf-8") as f:
        json.dump(lignes, f, indent=2, ensure_ascii=False)
    fichiers.append("rapport.json")

# Résumé dans le terminal
# "Plus actif" = celui qui a le plus d'articles + commentaires reçus + tâches terminées + albums
plus_actif = max(lignes, key=lambda l: l["articles"] + l["commentaires_recus"] + l["taches"] * l["taux_termine"] / 100 + l["albums"])
moyenne = sum(l["taux_termine"] for l in lignes) / len(lignes)
print("Rapport généré :", " et ".join(fichiers))
print(f"Utilisateur le plus actif : {plus_actif['nom']}")
print(f"Taux moyen de tâches terminées : {moyenne:.1f} %")
print(f"Requêtes HTTP envoyées : {api.nb_requetes}")
