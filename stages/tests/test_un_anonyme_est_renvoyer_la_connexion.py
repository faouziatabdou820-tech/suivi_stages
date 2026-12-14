from http import client

from django.urls import reverse
import pytest
from stages.models import Candidature


# def test_un_anonyme_est_renvoyé_à_la_connexion(client, offre, ):
#     response = client.post(
#         reverse("stages:candidater_offre", args=[offre.pk]),
#     )

#     assert response.status_code == 302
#     assert response.headers["Location"].startswith("/accounts/login")
#     assert not Candidature.objects.exists()


# def test_un_etudiant_candidat_en_son_propre_nom(client, offre, etudiants):
#     etudiant = etudiants[0]
#     client.force_login(etudiant.user)
#     client.post(
#         reverse("stages:candidater_offre", args=[offre.pk]),
#     )
#     assert Candidature.objects.get().etudiant == etudiant


# def test_un_tuteur_ne_peut_pas_candidater(client, offre, tuteur):
#     client.force_login(tuteur.user)
#     response = client.post(
#        reverse("stages:candidater_offre", args=[offre.pk]),
#         )
#     assert response.status_code == 403


# def test_un_tuteur_peut_approuver_une_candidature(client, offre, tuteur,
#                                                   etudiants):
#     etudiant = etudiants[0]
#     candidature = Candidature.objects.create(
#         offre=offre,
#         etudiant=etudiant,
#     )

#     client.force_login(tuteur.user)
#     response = client.post(
#         reverse("stages:changer_status_candidature", args=[candidature.pk]),
#         {"status": "retenue"}
#     )
#     assert response.status_code == 302


# def test_un_tuteur_ne_peut_pas_approuver_une_candidature(client,
# offre, tuteur,
#                                                          etudiants):
#     etudiant = etudiants[0]
#     candidature = Candidature.objects.create(
#         offre=offre,
#         etudiant=etudiant,
#     )
#     client.force_login(tuteur.user)
#     response = client.post(
#         reverse("stages:changer_status_candidature", args=[candidature.pk]),
#         {"status": "retenue"}
#     )
#     assert response.status_code == 404


def test_changer_status_candidature(offre,client, etudiants,entreprise,tuteur):
    etudiant = etudiants[0]
    candidature = Candidature.objects.create(
        offre=offre,
        etudiant=etudiant,
        date_depot="2027-04-05",
    )
    
    client.force_login(tuteur.user)
    response = client.post(
        reverse("stages:modifier_statut_candidature", args=[candidature.pk]),
        {"statut": "retenue"}
    )
    assert response.status_code == 302
    candidature.refresh_from_db()
    assert candidature.statut == Candidature.Statut.RETENUE


@pytest.mark.django_db
def test_un_visiteur_non_conneccté(client, offre):
    response = client.post(
        reverse("stages:modifier_statut_candidature", args=[1]),
        {"status": "retenue"}
    )
    assert response.status_code == 302
    assert response.headers["Location"].startswith("/accounts/login")



def etudiant_connecté_recoit_une_erreur_404(client, offre, etudiants):
    etudiant = etudiants[0]
    candidature = Candidature.objects.create(
        offre=offre,
        etudiant=etudiant,
        date_depot="2027-04-05",
    )
    client.force_login(etudiant.user)
    response = client.post(
        reverse("stages:modifier_statut_candidature", args=[candidature.pk]),
        {"statut": "retenue"}
    )
    assert response.status_code == 403
    