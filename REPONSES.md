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

`/materiels/ord-0001/` : c'est le routeur de Django. La référence ne respecte pas
l'expression du convertisseur, aucune route ne correspond et aucune vue n'est appelée.

`/materiels/ZZZ-9999/` : c'est notre vue `fiche`. La référence est bien formée, la route
correspond, la vue est appelée, `chercher` lève `MaterielIntrouvable` et la vue la
transforme en `Http404`.

## Question 9

Django essaie les routes dans l'ordre et s'arrête à la première qui correspond.
`<slug:page>/` accepte n'importe quelle adresse d'un seul segment (lettres, chiffres,
tirets). Placée en premier, elle intercepte donc `/etat/` et `/admin/`, dont les vues ne
sont plus jamais appelées. `/` et `/materiels/ORD-0001/` ne sont pas touchées, car un
slug n'est jamais vide et ne contient pas de `/`. Il faut placer cette route en dernier,
après les routes plus précises.

## Question 10

Le client de l'API est un programme, pas une personne : il attend du JSON. Une page HTML
ferait échouer son décodage, et il ne pourrait pas lire la cause de l'erreur. Avec le
statut 404 et `{"erreur": "Matériel inconnu"}`, il détecte l'erreur grâce au statut et
peut afficher le message. La page 404 du site, avec son lien de retour au catalogue,
n'a d'intérêt que dans un navigateur.
