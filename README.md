## API de Location de Médias (BusterBlock)

## Description
Cette API REST a pour objectif de résoudre la complexité opérationnelle d'un service de location de médias pour la succursale fictive de **BusterBlock**. Elle permet de gérer de manière centralisée et automatisée le catalogue (films et jeux vidéo), les transactions de location, et les différents types d'utilisateurs. L'objectif est d'assurer une gestion plus efficace et d'optimiser l'expérience utilisateur.

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor "personne non-membre" as nonMember

rectangle "API publique de BusterBlock" {
  nonMember --> (Consulter le répertoire des médias)
  nonMember --> (Rechercher un item par titre)
  nonMember --> (Consulter le détail d'un item)
  nonMember --> (Inscription au service)
}
@enduml
```

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor "Membre" as member

rectangle "Accès Membre (BusterBlock API)" {
  member --> (1. Consulter le répertoire des médias)
  member --> (2. Rechercher des items)
  member --> (3. Location des items)
  member --> (4. Retour des items)
  member --> (5. Ré-inscription / Gestion Abonnement)
}
@enduml
```

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor "Employé" as employee

rectangle "Accès Employé (BusterBlock API)" {
  employee --> (1. Consulter le répertoire des médias)
  employee --> (2. Rechercher des items)
  employee --> (3. Modifier la location / disponibilité)
}
@enduml
```

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle

actor "Manager" as manager

rectangle "Accès Manager (BusterBlock API)" {
  manager --> (1. Consulter le répertoire des médias)
  manager --> (2. Rechercher des items)
  manager --> (3. Location des items)
  manager --> (4. Retour des items)
  manager --> (5. Modifier la location / disponibilité)
  manager --> (6. Modifier/Ajouter/Supprimer l’item)
  manager --> (7. Manipuler les abonnements)
}
@enduml
```

## Installation
Étapes à suivre pour installer l'API sur un serveur.

À venir

## Usage

Le fonctionnement de l'API dépend des droits d'accès de l'utilisateur.

### Droits d'Accès et Authentification

Voici un aperçu des permissions par rôle :

| Acteur | Lecture du Répertoire | Inscription/Ré-inscription | Location/Retour d'Items | Modification Location/Disponibilité | CRUD sur les Médias (Item) | Manipuler Abonnements |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Non-Membre** | ✔️ | ✔️ (Inscription) | ❌ | ❌ | ❌ | ❌ |
| **Membre** | ✔️ | ✔️ (Ré-inscription) | ✔️ | ❌ | ❌ | ✔️ (Ré-inscription) |
| **Employé** | ✔️ | ❌ | ❌ | ✔️ | ❌ | ❌ |
| **Manager** | ✔️ | ❌ | ✔️ | ✔️ | ✔️ (Ajout/Modif./Suppr.) | ✔️ |

### Exemples de Requêtes (Simulation)

Voici une simulation des requêtes HTTP pour chaque rôle, utilisant le domaine fictif `https://BusterBlock/api/v1`.

#### Requêtes pour les Non-Membres

| Action | Méthode & Endpoint | Détails |
| :--- | :--- | :--- |
| **Lister tous les médias** | `GET /medias` | Retourne la liste complète du catalogue. |
| **Rechercher un média par titre** | `GET /medias?titre=Comment%Passer%Un%Projet` | Recherche filtrée par mot-clé dans le titre. |
| **Consulter le détail d'un item** | `GET /medias/420` | Retourne les informations complètes d'un média spécifique. |

#### Requêtes pour les Membres

| Action | Méthode & Endpoint | Corps (Body) |
| :--- | :--- | :--- |
| **Emprunter un item** | `POST /locations` | `{ "id_membre": 1, "id_media": 420 }` |
| **Retourner un item** | `PATCH /locations/{id_location}` | `{ "date_retour": "2025-09-23" }` |

#### Requêtes pour les Gestionnaires (Employé / Manager)

| Action | Rôle | Méthode & Endpoint | Corps (Body) |
| :--- | :--- | :--- | :--- |
| **Modifier la disponibilité** | Employé/Manager | `PUT /medias/420` | `{ "disponible": false }` |
| **Ajouter un item** | Manager | `POST /medias` | `{ "titre": "Nouveau Film", "type_media": "film", "genre": "Horreur", "disponible": true }` |
| **Supprimer un item** | Manager | `DELETE /medias/420` | |

---

## Contributeurs


### Modèle Relationnel (Tien)


```plantuml
@startuml
hide methods
skinparam classAttributeIconSize 0

entity Membres {
  *id_membre: INT <<PK>>
  --
  nom: VARCHAR(50)
  prenom: VARCHAR(50)
  courriel: VARCHAR(80) <<Unique>>
  mot_de_passe: VARCHAR(255)
  abonnement_valide: BOOLEAN
}

entity Medias {
  *id_media: INT <<PK>>
  --
  titre: VARCHAR(100)
  type_media: VARCHAR(50)
  genre: VARCHAR(50)
  resume: TEXT
  disponible: BOOLEAN
}

entity Locations {
  *id_location: INT <<PK>>
  --
  id_membre: INT <<FK>>
  id_media: INT <<FK>>
  date_location: TIMESTAMP
  date_retour: TIMESTAMP <<Nullable>>
}

Membres "1" -- "0..*" Locations : "loue"
Medias "1" -- "0..*" Locations : "est loué"
@enduml

```

### Retour Item (Tien)

```plantuml
@startuml
' Actors
actor "Membre" as member
participant "Application cliente" as app
participant "API REST de BusterBlock" as api
participant "Base de données" as db

' Sequence flow
member -> app : retourne un item
app -> api : PUT /api/v1/locations/{id_location}
note right of api
  Requête pour mettre à jour
  le statut de la location.
end note

api -> db : SELECT * FROM Locations WHERE id_location = {id}
note right of db
  Vérifie que la location
  existe.
end note

db --> api : données de la location
api -> db : UPDATE Locations SET date_retour = {date_courante} WHERE id_location = {id}
note right of db
  Met à jour la date de retour.
end note

api -> db : UPDATE Medias SET disponible = TRUE WHERE id_media = {id}
note right of db
  Rend l'item à nouveau
  disponible.
end note

db --> api : confirmation
api --> app : 200 OK
app --> member : Confirmation du retour de l'item
@enduml

```

### Recherche des items (Eloge)

```plantuml
@startuml
title Rechercher des items (BusterBlock)

actor "Utilisateur (non-membre ou membre)" as user
participant "Application cliente" as client
participant "API REST BusterBlock" as api
database "BD BusterBlock" as bd

user -> client : Entrer un mot-clé et lancer la recherche
client -> api : GET /api/v1/medias?titre=motclé
api -> bd : Chercher les items correspondant au mot-clé
bd -> api : Retourner la liste d’items
api -> client : 200 OK [liste d’items JSON]
client -> user : Afficher la liste des résultats
@enduml

```

### Recherche des items sans resultats (Eloge)

```plantuml
@startuml
title Rechercher des items (aucun résultat trouvé)

actor "Utilisateur" as user
participant "Application cliente" as client
participant "API REST BusterBlock" as api
database "BD BusterBlock" as bd

user -> client : Entrer un mot-clé (ex. "FilmInexistant")
client -> api : GET /api/v1/medias?titre=FilmInexistant
api -> bd : Rechercher les items correspondant
bd -> api : Aucun item trouvé
api -> client : 200 OK []
client -> user : Afficher "Aucun résultat"
@enduml
```

### Description d'un item (Eloge)

```plantuml
@startuml
title Description d’un item (BusterBlock)

actor "Utilisateur (non-membre ou membre)" as user
participant "Application cliente" as client
participant "API REST BusterBlock" as api
database "BD BusterBlock" as bd

user -> client : Cliquer sur un item
client -> api : GET /api/v1/medias/{id}
api -> bd : Rechercher l’item par son id
bd -> api : Retourner les informations de l’item
api -> client : 200 OK {détails item JSON}
client -> user : Afficher la description complète
@enduml

```

## Licence

API de locations de Medias © 2025 by Richard Tien Tran, Lucas Bidault-Meresse, Eloge Assiobo Kossi Mawuli et Matthew Sabourin est distribué sous licence CC BY-NC-SA 4.0.
Pour consulter les détails de la licence, visitez https://creativecommons.org/licenses/by-nc-sa/4.0/

## État du projet et développement futur

À venir