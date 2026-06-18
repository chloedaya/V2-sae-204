

from django.shortcuts import render
from .models import Donnees

def accueil(request):
    return render(request, 'parasol/accueil.html')

def liste_donnees(request):
    donnees = Donnees.objects.all()

    return render(
        request,
        'parasol/donnees.html',
        {'donnees': donnees}
    )