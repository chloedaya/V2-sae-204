from django.db import models
class Capteurs(models.Model):
    id = models.AutoField(primary_key=True)
    nom_capteurs = models.CharField(max_length=100, unique=True)
    piece = models.CharField(max_length=100)
    emplacement = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField()

    class Meta:
        db_table = 'capteurs'

    def __str__(self):
        return self.nom_capteurs

class Donnees(models.Model):
    id = models.AutoField(primary_key=True)

    capteurs = models.ForeignKey(
        Capteurs,
        on_delete=models.CASCADE,
        db_column='capteur_id',
        related_name='donnees'
    )

    valeur = models.FloatField()
    timestamp = models.DateTimeField()

    class Meta:
        db_table = 'donnees'

    def __str__(self):
        return f"{self.capteurs.nom_capteurs} - {self.valeur}"
