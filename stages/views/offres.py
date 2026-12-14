from django.http import HttpRequest
from django.shortcuts import get_object_or_404, redirect, render
from forms import OffreForm
from stages.models import Offre, offre
from stages.models.entreprise import Entreprise


def _offres():
    return Offre.objects.select_related("entreprise").prefetch_related
    ("competence")


def offre_liste(request):
    return render(request, "stages/offre_liste.html", {"offres": _offres()})


def offre_detail(request, pk): 
    offre = get_object_or_404(Offre, pk=pk)
    return render(request, "stages/offre_detail.html", {"offre": offre})


def publier_offre(request: HttpRequest, entreprise_id: int) -> HttpRequest:
    entreprise = get_object_or_404(Entreprise, pk=entreprise_id)
    # competences = Competence.objects.all()
    if request.method == "POST":
        form = OffreForm(request.POST)
        if form.is_valid():
            Offre = form.save(commit=False)
            Offre.entreprise = entreprise
            Offre.save()
            form.save_m2m()
        return redirect("Stages:detail_offre ", offre.pk)
    else:
        form = OffreForm()
    return render(
        request,
        "stages/publier_offre.html",
        {"entreprise": entreprise, "form": form},)
    
    