-- ==============================
-- DATABASE: BusterBlock_DB
-- Richard Tien Tran, Lucas Bidault-Meresse, Eloge Assiobo Kossi Mawuli & Matthew Sabourin
-- ==============================
 
USE BusterBlock_DB;
 
-- ==============================
--   MAGASINS
-- ============================
INSERT INTO Magasins (nom, adresse, telephone, status) VALUES
('VidéoMax Montréal', '145 Rue Sainte-Catherine, Montréal, QC', '514-890-1234', 'ouvert'),
('Cinéma-Club Laval', '2100 Boulevard Le Corbusier, Laval, QC', '450-322-8877', 'fermé'),
('SuperVidéo Québec', '84 Rue Saint-Jean, Québec, QC', '418-652-0911', 'ouvert'),
('FilmZone Gatineau', '200 Boulevard Gréber, Gatineau, QC', '819-777-4321', 'ouvert'),
('MegaMovie Sherbrooke', '91 Rue King Ouest, Sherbrooke, QC', '819-563-2233', 'fermé'),
('VideoÉlite Trois-Rivières', '50 Rue des Forges, Trois-Rivières, QC', '819-370-9955', 'ouvert'),
('LocaFilm Longueuil', '123 Rue Saint-Charles Ouest, Longueuil, QC', '450-677-0910', 'ouvert'),
('CinéMag Repentigny', '79 Boulevard Brien, Repentigny, QC', '450-581-1222', 'ouvert'),
('MovieHouse Drummondville', '15 Rue Lindsay, Drummondville, QC', '819-478-3344', 'ouvert'),
('Cinérama Lévis', '44 Route du Président-Kennedy, Lévis, QC', '418-835-5566', 'fermé');
 
-- ============================
--   MEMBRES
-- ============================
INSERT INTO Membres (nom, prenom, courriel, mot_de_passe, abonnement_valide) VALUES
('Tremblay', 'Marc', 'marc.tremblay@gmail.com', 'hash123', TRUE),
('Dubois', 'Émilie', 'emilie.dubois@hotmail.com', 'hash124', TRUE),
('Roy', 'Jonathan', 'jonathan.roy@yahoo.ca', 'hash125', FALSE),
('Lefebvre', 'Sophie', 'sophie.lefebvre@gmail.com', 'hash126', TRUE),
('Gagnon', 'Lucas', 'lucas.gagnon@outlook.com', 'hash127', TRUE),
('Bouchard', 'Camille', 'camille.bouchard@gmail.com', 'hash128', FALSE),
('Morin', 'Antoine', 'antoine.morin@gmail.com', 'hash129', TRUE),
('Fortin', 'Isabelle', 'isabelle.fortin@gmail.com', 'hash130', TRUE),
('Pelletier', 'Alexandre', 'alexandre.pelletier@gmail.com', 'hash131', TRUE),
('Lavoie', 'Chloé', 'chloe.lavoie@gmail.com', 'hash132', FALSE);
 
-- ============================
--   FILMS
-- ============================
INSERT INTO Films (id_magasin, titre, genre, resume, disponible) VALUES
(1, 'Le Dernier Combat', 'Action', 'Un soldat tente de survivre dans un monde post-apocalyptique.', TRUE),
(1, 'Amour de Neige', 'Romance', 'Deux inconnus se rencontrent dans un chalet isolé.', FALSE),
(2, 'L’Ombre du Passé', 'Thriller', 'Un détective découvre un secret de famille bouleversant.', TRUE),
(3, 'Rires et Larmes', 'Comédie dramatique', 'Une mère célibataire apprend à rire à nouveau.', TRUE),
(4, 'L’Étoile du Nord', 'Science-fiction', 'Un équipage spatial se perd dans une galaxie lointaine.', TRUE),
(5, 'Sous la Pluie', 'Drame', 'Un musicien lutte contre sa dépendance et son passé.', FALSE),
(6, 'L’Invasion des Chats Zombies', 'Horreur', 'Des chats mutants attaquent une petite ville.', TRUE),
(7, 'Réalité Virtuelle', 'Science-fiction', 'Un programmeur est piégé dans son propre jeu.', TRUE),
(8, 'Cuisine en Folie', 'Comédie', 'Un chef maladroit essaie de sauver son restaurant.', TRUE),
(9, 'Les Rivages du Temps', 'Fantastique', 'Une jeune femme voyage à travers les époques.', FALSE);
 
-- ============================
--   LOCATIONS
-- ============================
INSERT INTO Locations (id_membre, id_film, date_location, date_retour) VALUES
(1, 2, '2025-09-20', '2025-09-27'),
(2, 6, '2025-10-01', '2025-10-08'),
(3, 10, '2025-09-15', '2025-09-22'),
(4, 1, '2025-09-28', '2025-10-05'),
(5, 9, '2025-10-05', '2025-10-12'),
(6, 3, '2025-10-06', '2025-10-13'),
(7, 5, '2025-09-25', '2025-10-02'),
(8, 8, '2025-09-30', '2025-10-07'),
(9, 7, '2025-10-02', '2025-10-09'),
(10, 4, '2025-10-10', '2025-10-17');