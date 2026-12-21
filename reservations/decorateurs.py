from functools import wraps
from time import perf_counter


def chronometrer(vue):
    """Ajoute à la réponse l'en-tête X-Duree-ms : la durée de la vue."""

    @wraps(vue)
    def vue_chronometree(request, *args, **kwargs):
        debut = perf_counter()
        reponse = vue(request, *args, **kwargs)
        duree_ms = (perf_counter() - debut) * 1000
        reponse["X-Duree-ms"] = f"{duree_ms:.2f}"
        return reponse

    return vue_chronometree
