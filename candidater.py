from django import forms
from stages.models import Candidature


class CandidatureForm(forms.ModelForm):

    class Meta:
        model = Candidature
        fields = [
            "date_depot"

        ]


class ModifierStatutCandidatureForm(forms.ModelForm):

    class Meta:
        model = Candidature
        fields = [
            "statut"

        ]