from django.http import HttpResponse


def etat(request):
    """Page de supervision : répond OK tant que le site fonctionne."""
    return HttpResponse("OK", content_type="text/plain")
