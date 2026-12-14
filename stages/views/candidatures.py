from datetime import datetime
from django.http import HttpRequest
from django.shortcuts import get_object_or_404, render, redirect
import pytest
from stages.models.candidature import Candidature
from stages.models.etudiant import Etudiant
from stages.models.offre import Offre
from candidater import CandidatureForm,ModifierStatutCandidatureForm
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import Group, Permission, User

@pytest.fixture
def group_etudiant(db):
    groupe = Group.objects.create(name="etudiants")
    permission = Permission.objects.get(codename="add_candidature")
    groupe.permissions.add(permission)
    return groupe


@pytest.fixture
def etudiants(db, group_etudiant):
    etudiants = []
    for numero, (prenom, nom, sexe) in enumerate(
        [
            ("Afi", "Mensah", "F"),
            ("Kodjo", "Agbeko", "M"),
            ("Yawa", "Tchalla", "F"),
        ]
    ):
        etudiants.append(
            Etudiant.objects.create(
                user=User.objects.create_user(username=f"IF-{numero:03}"),
                nom=nom,
                prenom=prenom,
                sexe=sexe,
                date_naissance=datetime.date(2004, 1, 1),
                email=f"{prenom.lower()}@ifnti.example",
                matricule=f"IF-{numero:03}",
                promotion=2027,
            )
        )
        group_etudiant.user_set.set(etudiant.user for etudiant in etudiants)
    return group_etudiant


@login_required
def candidater_offre(request: HttpRequest, etudiant_id: int, offre_id: int):
    offre = get_object_or_404(Offre, pk=offre_id)
    etudiant = get_object_or_404(Etudiant, pk=etudiant_id)

    if request.method == "POST":
        form = CandidatureForm(request.POST)
        if form.is_valid():
            Candidature = form.save(commit=False)
            Candidature.etudiant = etudiant
            Candidature.offre = offre
            Candidature.statut = Candidature.Statut.DEPOSEE

            Candidature.save()
            return redirect("stages:offre_detail", offre_id)
    else:
        form = CandidatureForm()
    return render(
        request,
        "stages/candidature_offre.html",
        {"offre": offre, "etudiant": etudiant, "form": form},
    )

@login_required
def modifier_statut_candidature(request: HttpRequest, candidature_id: int):
    candidature = get_object_or_404(Candidature, pk=candidature_id)

    if request.method == "POST":
        form = ModifierStatutCandidatureForm(request.POST, instance=candidature)
        if form.is_valid():
            form.save()
            return redirect("stages:offre_detail", candidature.offre.id)
    else:
        form = ModifierStatutCandidatureForm(instance=candidature)

    return render(
        request,
        "stages/modifier_statut_candidature.html",
        {"form": form, "candidature": candidature},
    )


@login_required
@permission_required("stages.add_candidature", raise_exception=True)
def candidature_offre(request: HttpRequest, offre_id: int):
    offre = get_object_or_404(Offre, pk=offre_id)
    etudiant = get_object_or_404(Etudiant, user=request.user)

    if request.method == "POST":
        form = CandidatureForm(request.POST)
        if form.is_valid():
            candidature = form.save(commit=False)
            candidature.etudiant = etudiant
            candidature.offre = offre
            candidature.statut = Candidature.Statut.DEPOSEE
            candidature.save()
            return redirect("stages:offre_detail", offre_id=offre.id)
    else:
        form = CandidatureForm()

    return render(
        request,
        "stages/candidature_offre.html",
        {"offre": offre, "etudiant": etudiant, "form": form},
    )
