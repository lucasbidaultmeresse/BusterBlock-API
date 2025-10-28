import pytest
from pytest_bdd import given, then, parsers
from tests.DonneesTest.donneesMagasins import magasins


# --------------------------
# GIVEN
# --------------------------

@given(parsers.parse("un magasin existant avec l'identifiant {id_magasin:d}"), target_fixture="magasinAttendu")
def documenterMagasin(id_magasin):
    """Retourne un magasin existant à partir des données de test."""
    for magasin in magasins:
        if magasin.id == id_magasin:
            return magasin
    pytest.fail(f"Magasin avec l'id {id_magasin} non trouvé dans les données de test.")


@given(parsers.parse("aucun magasin existant avec l'identifiant {id_magasin:d}"))
def documenterMagasinInexistant(id_magasin):
    """Aucun magasin ne correspond à l'identifiant fourni."""
    pass


# --------------------------
# FONCTION DE VALIDATION
# --------------------------

def validerInformationsMagasin(magasinAttendu, magasinReçu):
    """Compare les champs importants du magasin attendu et reçu."""
    champs = ["id", "nom", "adresse", "telephone", "statut"]
    for champ in champs:
        attendu = getattr(magasinAttendu, champ)
        reçu = magasinReçu[champ]
        assert reçu == attendu, f"Différence sur le champ '{champ}': attendu={attendu}, reçu={reçu}"


# --------------------------
# THEN
# --------------------------

@then("la réponse contient les informations du magasin")
def vérifierInformationsMagasin(magasinAttendu, réponse):
    """Vérifie que la réponse contient les informations correctes du magasin."""
    magasinReçu = réponse.json()
    validerInformationsMagasin(magasinAttendu, magasinReçu)


@then("la réponse contient la liste des magasins correspondants")
def vérifierListeMagasins(réponse):
    """Vérifie que la réponse contient une liste de magasins (au moins un)."""
    liste = réponse.json()
    assert isinstance(liste, list), "La réponse devrait être une liste."
    assert len(liste) > 0, "Aucun magasin n'a été trouvé alors qu'il devrait y en avoir au moins un."


@then("la réponse contient une liste vide et un message d'absence de résultat")
def vérifierListeVideEtMessage(réponse):
    """Vérifie que le système indique qu'aucun magasin ne correspond."""
    corps = réponse.json()
    assert corps["magasins"] == [], "La liste des magasins devrait être vide."
    assert "aucun magasin" in corps["message"].lower(), "Le message d'erreur attendu est manquant ou incorrect."
