# TP2 – Scripter avec une API REST (JSONPlaceholder)

Prérequis : Python 3.10+. Installation dans un environnement virtuel :

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Chaque script se lance ensuite avec `python exN.py` (environnement activé).

| Fichier | Exercice |
|---|---|
| `ex1.py` | 1 – Première requête GET |
| `ex2.py` | 2 – Paramètres et filtrage |
| `ex3.py` | 3 – Combiner plusieurs ressources |
| `ex4.py` + `blog.py` | 4 – POST, PUT, PATCH, DELETE + client en ligne de commande |
| `ex5.py` | 5 – Gestion des erreurs |
| `api.py` + `rapport.py` | 6 – Rapport d'activité (génère `rapport.csv` et `rapport.json`) |
| `tp2.ipynb` | Notebook pour tester tous les exercices et lire les réponses (kernel `.venv`) |

## Réponses aux questions

**Ex 1** : `reponse.json()` renvoie un `dict` pour un seul élément (`/users/1`) et une `list` de `dict` pour une collection (`/users`).

**Ex 2.4** : méthode a (10 requêtes) ≈ 0,5 s, méthode b (1 requête) ≈ 0,06 s. Chaque requête HTTP paie un aller-retour réseau et un temps de réponse du serveur, donc 10 requêtes coûtent environ 10 fois plus. Regrouper 200 tâches en Python est quasi instantané.

**Ex 3.4** : la version optimisée envoie **3 requêtes** (`/users`, `/posts`, `/comments`). Tous les utilisateurs ont reçu 50 commentaires (égalité), le premier, Leanne Graham, est affiché.

**Ex 4** :
- POST renvoie **201 Created** (et non 200) car une nouvelle ressource a été créée ; id attribué : 101.
- Avec PUT en n'envoyant que le titre, **`body` et `userId` disparaissent** (remplacement complet). PATCH ne change que le titre.
- DELETE renvoie **200** avec un corps vide `{}`.

**Ex 5** : `/users/999` renvoie **404** et `reponse.json()` vaut `{}`.

| Situation | Exception ou code | Réaction du script |
|---|---|---|
| Ressource introuvable | 404 → `HTTPError` (via `raise_for_status()`) | Message clair, renvoie `None`, pas de nouvel essai |
| Serveur injoignable | `requests.exceptions.ConnectionError` | Message, nouvel essai après 1 s puis 2 s |
| Réponse trop lente | `requests.exceptions.Timeout` (`timeout=2`) | Message, nouvel essai après 1 s puis 2 s |
| Erreur serveur | Code 5xx (500, 502, 503…) | Message, nouvel essai après 1 s puis 2 s |

**Ex 6** : `python rapport.py` envoie **5 requêtes** (une par route). Taux moyen de tâches terminées : 45 %. Si l'API est injoignable, le script affiche un message et s'arrête.

Options : `--user 3` (rapport d'un seul utilisateur) et `--format csv` ou `--format json` (un seul fichier ; par défaut les deux). Exemple : `python rapport.py --user 3 --format csv`.
