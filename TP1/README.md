# TP1 – Utilisation d'une API (TMDB)

## Fichiers
- `TP1_TMDB.postman_collection.json` : la collection Postman (une requête par exercice, chacune documentée)
- `TMDB.postman_environment.json` : l'environnement avec la variable `api_key`

## Mise en place
1. Créer un compte sur themoviedb.org → Paramètres → API → copier la **clé API (v3)**.
2. Dans Postman : **Import** → importer les deux fichiers.
3. Ouvrir l'environnement **TMDB**, coller la clé dans `api_key`, puis sélectionner l'environnement en haut à droite.
4. Envoyer les requêtes une par une.

## Réponses

| Exercice | Requête | Résultat |
|---|---|---|
| 1.1 | `GET /search/movie?query=Inception` | Liste des films "Inception" (ID 27205) |
| 1.2 | `GET /discover/movie?primary_release_year=2010&vote_average.gte=7.5&vote_count.gte=1000&sort_by=vote_average.desc` | Films de 2010 bien notés (dont Inception) |
| 2 | `GET /movie/27205?append_to_response=credits` | Titre, date, synopsis, note, acteurs |
| 3 | `GET /search/person?query=Leonardo DiCaprio` | ID TMDB de DiCaprio : **6193** |
| 4 | `GET /person/6193/movie_credits` | Sa filmographie (`cast[]`) |
| 5 | `GET /movie/popular?page=1` puis `page=2` | 20 films par page → pages 1 et 2 pour avoir les 30 premiers |
| 6 | `GET /movie/{id}` pour chaque film | Voir ci-dessous |

### Exercice 6 : notes TMDB des films de DiCaprio

Films retenus : 27205, 1422, 11324, 68718, 106646, 597, 640.
Lancer chaque requête du dossier « Exercice 6 » et noter `vote_average` :

| Film | ID | Note TMDB |
|---|---|---|
| Inception | 27205 | 8,373 |
| Les Infiltrés | 1422 | 8,160 |
| Shutter Island | 11324 | 8,194 |
| Django Unchained | 68718 | 8,194 |
| Le Loup de Wall Street | 106646 | 8,027 |
| Titanic | 597 | 7,900 |
| Arrête-moi si tu peux | 640 | 7,978 |

Notes relevées le 10/12/2026 (elles évoluent avec le temps).

**Top 3** :
1. **Inception** : 8,373
2. **Django Unchained** : 8,194
3. **Shutter Island** : 8,194

Django Unchained et Shutter Island sont à égalité ; Django Unchained passe devant car il a plus de votes (29 131 contre 26 980).

## Exercice 7 : publier la documentation
1. Dans Postman, cliquer sur la collection → onglet **Documentation** (les descriptions des requêtes y apparaissent).
2. Cliquer sur **Publish**, garder les options par défaut, puis **Publish**.
3. Copier l'URL publique (`https://documenter.getpostman.com/view/...`).
4. **Vérifier** : ouvrir l'URL dans une fenêtre de navigation privée (sans être connecté). Si la page s'affiche, la documentation est bien publiée et accessible depuis le web.

URL publiée : https://documenter.getpostman.com/view/60802951/2sBYPy1Wcp

**Réponse** : oui, l'URL est bien publiée. Ouverte sans être connecté à Postman, elle répond (code HTTP 200) et affiche la documentation « TP1 - API TMDB ». La clé API n'apparaît pas dans la page publiée.

> Attention : ne pas laisser sa vraie clé API dans les requêtes publiées (elle est dans l'environnement, qui n'est pas publié par défaut).
