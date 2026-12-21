from dataclasses import asdict

from django.http import JsonResponse

from .catalogue import MaterielIntrouvable, chercher, filtrer


def liste(request):
    """Tout le catalogue en JSON."""
    return JsonResponse({"materiels": [asdict(materiel) for materiel in filtrer()]})


def detail(request, reference):
    """Un matériel en JSON, ou une erreur 404 elle aussi en JSON."""
    try:
        materiel = chercher(reference)
    except MaterielIntrouvable:
        return JsonResponse({"erreur": "Matériel inconnu"}, status=404)
    return JsonResponse(asdict(materiel))
