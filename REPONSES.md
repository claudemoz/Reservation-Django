# TP 1 · Réponses

Binôme :

## Question 1

Le projet `config` représente le site : ses réglages (`settings.py`), ses routes
racines (`urls.py`) et ses points d'entrée pour le serveur (`wsgi.py`, `asgi.py`).
L'application `reservations` est un module fonctionnel : ses vues, ses templates et,
plus tard, ses modèles. Un projet contient plusieurs applications, et une application
peut être réutilisée dans un autre projet.

## Question 2

`/etat/` fonctionne encore : `config/urls.py` importe `reservations.views` comme un
module Python ordinaire, sans passer par `INSTALLED_APPS`, et la vue n'utilise aucun
template.

Les templates, eux, ne sont plus trouvés : avec `APP_DIRS = True`, Django ne cherche
que dans les dossiers `templates/` des applications installées. On obtient
`TemplateDoesNotExist: reservations/catalogue.html`, donc une erreur 500. Les modèles
et les migrations de l'application seraient ignorés eux aussi.

## Question 3


## Question 4


## Question 5


## Question 6


## Question 7


## Question 8


## Question 9


## Question 10
