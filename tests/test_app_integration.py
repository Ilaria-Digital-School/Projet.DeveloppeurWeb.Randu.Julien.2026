import sys
from pathlib import Path
from unittest.mock import patch

BACKEND = Path(__file__).resolve().parents[1] / "backend"
sys.path.insert(0, str(BACKEND))

import app as application
import reservation
import securite


@patch("securite.controler_acces")
@patch("reservation.trouver_reservation")
def test_client_ne_peut_pas_lire_reservation_autre_client(trouver, controler):
    controler.return_value = (
        {"utilisateurs": "U002", "role": securite.ROLE_CLIENT},
        None,
    )
    trouver.return_value = {"reservation": "R001", "utilisateurs": "U001"}

    application.app.config.update(TESTING=True)
    with application.app.test_client() as client:
        reponse = client.get(
            "/reservations/R001",
            headers={"Authorization": "Bearer jeton-test"},
        )

    assert reponse.status_code == 404
    assert reponse.get_json() == {"error": "Reservation introuvable !"}


@patch("securite.controler_acces")
@patch("utilisateur.inscrire")
def test_route_inscription(inscrire, controler):
    controler.return_value = (None, None)
    inscrire.return_value = (
        201,
        {"utilisateurs": "U001", "email": "nouveau@example.com", "role": "client"},
    )

    application.app.config.update(TESTING=True)
    with application.app.test_client() as client:
        reponse = client.post(
            "/inscription",
            json={
                "nom": "Dupont",
                "prenom": "Jean",
                "email": "nouveau@example.com",
                "mot_de_passe": "MotDePasse123",
                "telephone": "0102030405",
            },
        )

    assert reponse.status_code == 201
    assert reponse.get_json()["role"] == "client"


@patch("securite.controler_acces")
def test_client_ne_peut_pas_creer_hotel(controler):
    controler.return_value = (
        {"utilisateurs": "U002", "role": securite.ROLE_CLIENT},
        (403, {"error": "Droits insuffisants"}),
    )

    application.app.config.update(TESTING=True)
    with application.app.test_client() as client:
        reponse = client.post(
            "/hotels",
            json={"nom": "Hotel test"},
            headers={"Authorization": "Bearer jeton-test"},
        )

    assert reponse.status_code == 403
