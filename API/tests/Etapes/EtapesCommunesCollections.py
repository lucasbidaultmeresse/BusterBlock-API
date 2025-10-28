from pytest_bdd import then, parsers

@then(parsers.parse("le code de retour est {code:d}"))
def verifierCodeRetour(reponse, code):
    assert reponse.status_code == code

@then(parsers.parse("le message d'erreur indique \"{message}\""))
def verifierMessageErreur(reponse, message):
    donnees = reponse.json()
    assert message in donnees.get("detail", "").lower()