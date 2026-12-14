import datetime
import pytest
from stages.models import Competence, Entreprise, Etudiant, Offre
from django.contrib.auth.models import User
from stages.models.tuteur_entreprise import TuteurEntreprise


@pytest.fixture
def entreprise(db):
    entreprise = Entreprise.objects.create(
        nom="Sokodé Numérique",
        ville="Sokodé",
        secteur="Services informatiques",
        adresse="contact@sokode-numerique.example",
    )
    entreprise.save()
    return entreprise


def test_une_entreprise_s_affiche_avec_sa_ville(db):
    entreprise = Entreprise.objects.create(
        nom="sokode numerique",
        ville="sokode",
        secteur="service informatiques",
    )

    assert str(entreprise) == "sokode numerique (sokode)"


@pytest.fixture
def offre(entreprise):
    offre = Offre.objects.create(
        entreprise=entreprise,
        titre="Développeur Django junior",
        description="Stage de fin d'études pour un développeur Django junior.",
        date_debut=datetime.date(2027, 4, 5),
        date_fin=datetime.date(2027, 6, 25),
        nb_places=2,
    )
    offre.competence.add(Competence.objects.create(libelle="Django"))
    offre.save()
    return offre


@pytest.fixture
def etudiants(db):
    return [
        Etudiant.objects.create(
            user=User.objects.create_user(
                username=f"IF-{numero:03}", password="f@ouzic_08!"
            ),
            nom=nom,
            prenom=prenom,
            sexe=sexe,
            date_naissance=datetime.date(2004, 1, 1),
            email=f"{prenom.lower()}@ifnti.example",
            matricule=numero,
            promotion=2027,
        )
        for numero, (prenom, nom, sexe) in enumerate(
            [
                ("Afi", "Mensah", "F"),
                ("Kodjo", "Agbeko", "M"),
                ("Yawa", "Tchalla", "F"),
            ]
        )
    ]


@pytest.fixture
def tuteur(entreprise):
    return TuteurEntreprise(
        user=User.objects.create_user(username="tuteur"),
        entreprise=entreprise,
        nom="Tuteur",
        prenom="John",
        sexe="M",
        date_naissance=datetime.date(1980, 1, 1),
        email="john.tuteur@sokode-numerique.example",
    )


@pytest.fixture
def tuteur_concurent(entreprise):
            entreprise_concurent= Entreprise.objects.create(
            nom="Kara Numerique",
            ville="Kara", secteur="Services informatiques",
            adresse="contact@kara-numerique.example"),
            return TuteurEntreprise(
            user=User.objects.create_user(username="super tuteur concurent"),
            entreprise = entreprise_concurent,
            nom = "tuteur",
            prenom = "concurent",
            sexe = "M",
            date_naissance = datetime.date(1980, 1, 1),
            email = "abdoul@entreprise_concurent.example"

    )
