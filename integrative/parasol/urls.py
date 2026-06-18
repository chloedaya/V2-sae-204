from django.urls import path
from . import views

urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('donnees/', views.liste_donnees, name='liste_donnees'),
]