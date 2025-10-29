# language: fr

Fonctionnalité: Ajouter un magasin
  En tant que manager, je veux ajouter un nouveau magasin
  avec toutes ses informations (nom, adresse, contact, capacité)
  afin de permettre aux membres de savoir où les films sont
  disponibles et étendre la présence des films.

Scénario: Ajouter un magasin avec toutes les informations bonnes
  Étant donné un manager
  Quand il ajoute un magasin avec toutes les informations valides
  Alors le magasin est enregistré
  Et il est visible dans la liste des magasins
  Et le code de retour est 201

Scénario: Ajouter un magasin avec une ou plusieurs informations manquantes ou invalides
  Étant donné un manager
  Quand il ajoute un magasin avec des informations manquantes ou invalides
  Alors le système refuse l’ajout
  Et il renvoie un message d’erreur 400

Scénario: Ajouter un magasin sans avoir le role de manager
  Étant donné un utilisateur qui n’est pas manager
  Quand il tente d’ajouter un magasin
  Alors le système refuse l’opération
  Et le code de retour est 403
