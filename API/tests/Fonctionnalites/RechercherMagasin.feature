#language : fr

Fonctionnalité: Recherche d’un magasin
  En tant qu’utilisateur
  Je veux rechercher un magasin par son nom, sa ville ou son code postal
  Afin de savoir rapidement où un film est disponible ou quel magasin est le plus proche

  Scénario: Rechercher un magasin par son nom
    Étant donné qu’un magasin existant porte le nom "VidéoMax Montréal"
    Lorsque je recherche le magasin par le nom "VidéoMax Montréal"
    Alors le code de retour est 200
    Et la réponse contient les informations du magasin (nom, adresse, contact, capacité)

  Scénario: Rechercher un magasin par son adresse
    Étant donné que des magasins existent dans la ville "Québec", avec un code postal et une adresse complète
    Lorsque je recherche un magasin par son adresse
    Alors le code de retour est 200
    Et la réponse contient la liste des magasins situés à l'adresse avec leurs informations

  Scénario: Rechercher un magasin avec un critère inexistant
    Étant donné qu’aucun magasin n’existe dans la ville "Rouyn-Noranda"
    Lorsque je recherche un magasin par la ville "Rouyn-Noranda"
    Alors le code de retour est 200
    Et la réponse est une liste vide
    Et le message indique "Aucun magasin ne correspond à la recherche"

  Scénario: Rechercher sans fournir de critère
    Étant donné que des magasins existent dans le système
    Lorsque je recherche sans fournir de critère
    Alors le code de retour est 200
    Et la réponse contient la liste de tous les magasins actifs
