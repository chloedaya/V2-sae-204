from django.forms import ModelForm
from django.utils.translation import gettext_lazy as _
from . import models
from django import forms
from .models import Capteurs


class CapteursForm(forms.ModelForm):
    class Meta:
        model = Capteurs
        fields = ('nom_capteurs', 'emplacement')
        labels = {
            'nom_capteur': 'Nom du capteur',
            'emplacement': 'Emplacement'
        }

class DonneesForm(forms.ModelForm):
    class Meta:
        model = Donnees
        fields = ('capteurs', 'valeur')

        labels = {
            'capteurs': 'Capteur',
            'valeur': 'Température'
        }