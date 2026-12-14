from django.db import models
from .personne import Personne
from django.contrib.auth.models import User


from .entreprise import Entreprise


class TuteurEntreprise(Personne) : 

     #etudiant = models.ForeignKey(Etudiant,on_delete=models.SET_NULL,related_name="tuteurs")
    entreprise = models.ForeignKey(Entreprise,on_delete=models.PROTECT,related_name="tuteurs")
    user = models.OneToOneField(
             User,null= False, on_delete=models.CASCADE
         )
     



def __str__(self):
        return f"{self.prenom} {self.nom}"