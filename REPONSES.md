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

 Exception plutôt que None : l'appelant ne peut pas oublier le cas d'erreur sans s'en apercevoir. Avec None, l'oubli provoque plus loin une erreur peu claire. Avec l'exception, l'erreur apparaît au bon endroit avec la référence en cause, et une vue pourra la transformer en 404.

## Question 4

 L'étoile : elle oblige à nommer les arguments, comme dans filtrer(texte="micro", categorie="salles"). filtrer("micro", "salles") lève une TypeError. Cela évite d'inverser deux chaînes sans s'en rendre compte, et rend l'appel plus lisible.
## Question 5

`{% url %}` construit l'adresse à partir du nom de la route. L'adresse n'est écrite
qu'à un seul endroit, dans `urls.py` : si elle change, tous les liens suivent sans
toucher aux templates. Une erreur de nom ou d'argument lève `NoReverseMatch` dès
l'affichage de la page, alors qu'une adresse écrite à la main donnerait un lien mort
sans prévenir. `{% url %}` encode aussi les caractères spéciaux.

## Question 6

Le chemin identifie une ressource : `/materiels/ORD-0001/` désigne un matériel précis,
la référence est obligatoire et une référence inconnue donne une 404. La chaîne de
requête précise comment afficher une ressource : recherche, filtre, tri, pagination.
Elle est facultative : sans `?q=`, `/` affiche tout le catalogue, et une recherche
sans résultat donne une liste vide, pas une 404. C'est aussi le format qu'envoie
un formulaire HTML en GET.

## Question 7

`chercher` appartient au catalogue, qui est du Python pur et ne connaît pas le web.
`Http404` vient de Django et n'a de sens que pour répondre à une requête HTTP. En levant
`MaterielIntrouvable`, la fonction reste utilisable et testable sans Django (script,
commande, tests de la partie B), et chaque appelant choisit sa réaction : la vue HTML
en fait une page 404, une API peut renvoyer une erreur en JSON.

## Question 8


## Question 9


## Question 10
