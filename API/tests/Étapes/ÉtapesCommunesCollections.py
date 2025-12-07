from pytest_bdd import then, parsers

@then(parsers.parse("Le code de retour est {code:d}"))
def verifierCodeRetour(réponse, code):
    assert réponse.status_code == code

@then(parsers.parse('Le message d\'erreur est "{message}"'))
def verifierMessageErreur(réponse, message):
    données = réponse.json()
    assert message.lower() in données.get("detail", "").lower()
