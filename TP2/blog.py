# Exercice 4.4 : petit client en ligne de commande
# Utilisation :
#   python blog.py lire 5
#   python blog.py creer "Titre" "Contenu"
#   python blog.py modifier 5 "Nouveau titre"
#   python blog.py supprimer 5
import sys
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}

args = sys.argv[1:]
commande = args[0] if args else ""

if commande == "lire" and len(args) == 2:
    r = requests.get(f"{BASE_URL}/posts/{args[1]}")
elif commande == "creer" and len(args) == 3:
    r = requests.post(f"{BASE_URL}/posts", json={"title": args[1], "body": args[2], "userId": 1}, headers=HEADERS)
elif commande == "modifier" and len(args) == 3:
    r = requests.patch(f"{BASE_URL}/posts/{args[1]}", json={"title": args[2]}, headers=HEADERS)
elif commande == "supprimer" and len(args) == 2:
    r = requests.delete(f"{BASE_URL}/posts/{args[1]}")
else:
    print("Commandes : lire ID | creer TITRE CONTENU | modifier ID TITRE | supprimer ID")
    sys.exit(1)

print("Code :", r.status_code)
print(r.json())
