from django import forms
from stages.models import Offre


class OffreForm(forms.ModelForm):
    
    class Meta:
        model = Offre
        fields = [
            "titre",
            "description",
            "date_debut",
            "date_fin",
            "competence",
            "nb_places",
        ]     
