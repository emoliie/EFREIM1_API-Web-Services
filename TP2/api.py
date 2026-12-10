# Exercice 6 : fonctions d'appel à l'API (timeout + gestion des erreurs de l'exercice 5)
import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2
nb_requetes = 0  # compteur de requêtes HTTP envoyées


class ApiInjoignable(Exception):
    """Levée quand l'API ne répond pas après plusieurs essais."""


def appel_api(route, tentatives=3):
    """GET sur une route (ex. "/users"). Réessaie sur erreur réseau ou 5xx (1 s, 2 s, 4 s)."""
    global nb_requetes
    attente = 1
    for essai in range(tentatives):
        try:
            nb_requetes += 1
            reponse = requests.get(BASE_URL + route, timeout=TIMEOUT)
            if reponse.status_code < 500:
                reponse.raise_for_status()  # 4xx : erreur définitive, pas de nouvel essai
                return reponse.json()
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            pass
        if essai < tentatives - 1:
            time.sleep(attente)
            attente *= 2
    raise ApiInjoignable(f"Impossible de joindre {BASE_URL + route}")
