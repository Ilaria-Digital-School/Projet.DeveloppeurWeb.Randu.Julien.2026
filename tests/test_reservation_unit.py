import sys
from pathlib import Path
from unittest.mock import patch

import pytest

BACKEND = Path(__file__).resolve().parents[1] / "backend"
sys.path.insert(0, str(BACKEND))

import reservation
import utilisateur
import securite


@pytest.mark.parametrize("date", ["2026-12-31", "2027-01-01"])
def test_format_de_date_valide(date):
    assert reservation.est_date(date) is True


@pytest.mark.parametrize("date", ["31-12-2026", "2026/12/31", "", None])
def test_format_de_date_invalide(date):
    assert reservation.est_date(date) is False


def test_nombre_adultes_invalide():
    assert reservation.est_entier_entre(11, 1, 10) is False
    assert reservation.est_entier_entre(True, 1, 10) is False


def test_adresse_email_valide_et_invalide():
    assert utilisateur.erreur_champ("email", "client@example.com") is None
    assert utilisateur.erreur_champ("email", "clientexample.com") is not None


def test_mot_de_passe_trop_court():
    assert utilisateur.erreur_champ("mot_de_passe", "court") is not None


@patch("reservation.trouver_reservation")
def test_client_ne_peut_pas_lire_reservation_autre_client(trouver):
    trouver.return_value = {"reservation": "R001", "utilisateurs": "U001"}
    demandeur = {"utilisateurs": "U002", "role": securite.ROLE_CLIENT}

    statut, corps = reservation.une_reservation("R001", demandeur)

    assert statut == 404
    assert corps == {"error": "Reservation introuvable !"}


@patch("reservation.trouver_reservation")
def test_administrateur_peut_lire_reservation(trouver):
    trouver.return_value = {"reservation": "R001", "utilisateurs": "U001"}
    demandeur = {"utilisateurs": "U999", "role": securite.ROLE_ADMIN}

    statut, corps = reservation.une_reservation("R001", demandeur)

    assert statut == 200
    assert corps["reservation"] == "R001"
