from django.db import models

from .personne import Personne
from .competence import Competence
from django.contrib.auth.models import User
class Etudiant(Personne):
    matricule = models.IntegerField()
    promotion = models.CharField()

    competences = models.ManyToManyField(
        Competence,
        related_name="etudiants"
    )
    
    user = models.OneToOneField(
        User,null= True, on_delete=models.CASCADE
    )


    def __str__(self):
        return f"{self.prenom} {self.nom}"