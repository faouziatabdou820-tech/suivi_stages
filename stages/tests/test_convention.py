from datetime import datetime, timezone as dt_timezone
from unittest.mock import patch

import pytest
from django.db import IntegrityError

from stages.models import Convention


def fixer_annee(annee):
    return patch(
        "stages.models.convention.timezone.now",
        return_value=datetime(annee, 6, 15, 12, 0, tzinfo=dt_timezone.utc),
    )


@pytest.mark.django_db
def test_numerotation_sequentielle_meme_annee(creer_stage):
    with fixer_annee(2027):
        c1 = Convention.objects.create(stage=creer_stage())
        c2 = Convention.objects.create(stage=creer_stage())

    assert c1.numero == "CONV-2027-001"
    assert c2.numero == "CONV-2027-002"


@pytest.mark.django_db
def test_reinitialisation_nouvelle_annee(creer_stage):
    with fixer_annee(2027):
        Convention.objects.create(stage=creer_stage())

    with fixer_annee(2028):
        c_2028 = Convention.objects.create(stage=creer_stage())

    assert c_2028.numero == "CONV-2028-001"


@pytest.mark.django_db
def test_re_enregistrement_ne_change_pas_numero(creer_stage):
    with fixer_annee(2027):
        conv = Convention.objects.create(stage=creer_stage())

    with fixer_annee(2028):
        conv.date_signature = "2028-01-10"
        conv.save()

    assert conv.numero == "CONV-2027-001"


@pytest.mark.django_db
def test_suppression_ne_reutilise_pas_ancien_numero(creer_stage):
    with fixer_annee(2027):
        conventions = [
            Convention.objects.create(stage=creer_stage()) for _ in range(5)
        ]
        # Suppression de la troisième (CONV-2027-003)
        conventions[2].delete()

        sixieme = Convention.objects.create(stage=creer_stage())

    assert sixieme.numero == "CONV-2027-006"


@pytest.mark.django_db
def test_unicite_numero_en_base_de_donnees(creer_stage):
    with fixer_annee(2027):
        Convention.objects.create(stage=creer_stage())

    # On force manuellement un doublon pour vérifier la contrainte SQL
    doublon = Convention(stage=creer_stage(), numero="CONV-2027-001")
    with pytest.raises(IntegrityError):
        doublon.save()
