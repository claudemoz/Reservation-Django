from django.http import Http404, HttpResponse
from django.shortcuts import render

from .catalogue import (
    MaterielIntrouvable,
    chercher,
    compter_par_categorie,
    filtrer,
)


def etat(request):
    """Page de supervision : répond OK tant que le site fonctionne."""
    return HttpResponse("OK", content_type="text/plain")


def catalogue(request):
    """Tout le catalogue, ou le résultat de la recherche ?q=..."""
    q = request.GET.get("q", "")
    contexte = {
        "titre": "Catalogue",
        "materiels": filtrer(texte=q),
        "categories": compter_par_categorie(),
        "q": q,
    }
    return render(request, "reservations/catalogue.html", contexte)


def par_categorie(request, nom):
    """Les matériels d'une catégorie."""
    categories = compter_par_categorie()
    if nom not in categories:
        raise Http404(f"Catégorie inconnue : {nom}")
    contexte = {
        "titre": nom.capitalize(),
        "materiels": filtrer(categorie=nom),
        "categories": categories,
    }
    return render(request, "reservations/catalogue.html", contexte)


def fiche(request, reference):
    """La fiche d'un matériel."""
    try:
        trouve = chercher(reference)
    except MaterielIntrouvable as erreur:
        raise Http404(f"Matériel inconnu : {reference}") from erreur
    return render(request, "reservations/materiel.html", {"materiel": trouve})
