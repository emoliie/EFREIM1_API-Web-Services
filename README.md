# Travaux pratiques – API & Web Services (EFREI M1)

| TP | Sujet | Outils | Contenu |
|---|---|---|---|
| [TP1](TP1/) | Utilisation d'une API (TMDB) | Postman | Collection Postman, environnement, documentation publiée |
| [TP2](TP2/) | Scripter avec une API REST (JSONPlaceholder) | Python, `requests` | Scripts `exN.py`, client `blog.py`, rapport `rapport.py`, notebook |

Chaque dossier a son propre README avec les instructions et les réponses aux questions.

## TP1 – API TMDB avec Postman

- Importer `TP1_TMDB.postman_collection.json` et `TMDB.postman_environment.json` dans Postman.
- Renseigner sa clé API TMDB dans la variable `api_key` de l'environnement (ne jamais la commiter).
- Documentation publiée : https://documenter.getpostman.com/view/60802951/2sBYPy1Wcp

## TP2 – Scripts Python avec JSONPlaceholder

```bash
cd TP2
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python ex1.py
```

- `ex1.py` à `ex5.py` : un script par exercice
- `blog.py` : client en ligne de commande (`python blog.py lire 5`)
- `api.py` + `rapport.py` : rapport d'activité en CSV / JSON (`python rapport.py --user 3 --format csv`)
- `tp2.ipynb` : notebook pour tester et lire les réponses (kernel `.venv`)

## À ne pas rendre ni commiter

- `TP1/.env` : contient la clé API
- `TP2/.venv/` : environnement virtuel, propre à chaque machine
