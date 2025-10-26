-- ==============================
-- DATABASE: BusterBlock_DB
-- Richard Tien Tran, Lucas Bidault-Meresse, Eloge Assiobo Kossi Mawuli & Matthew Sabourin
-- ==============================
 
CREATE DATABASE IF NOT EXISTS BusterBlock_DB;
USE BusterBlock_DB;
 
-- ==============================
-- TABLE: Magasins
-- ==============================
CREATE TABLE Magasins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(255) NOT NULL,
    adresse VARCHAR(255) NOT NULL,
    telephone VARCHAR(255) NOT NULL UNIQUE,
    status VARCHAR(255) NOT NULL
);
 
-- ==============================
-- TABLE: Membres
-- ==============================
CREATE TABLE Membres (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(255) NOT NULL,
    prenom VARCHAR(255) NOT NULL,
    courriel VARCHAR(255) NOT NULL UNIQUE,
    mot_de_passe VARCHAR(255) NOT NULL,
    abonnement_valide BOOLEAN NOT NULL DEFAULT TRUE
);
 
-- ==============================
-- TABLE: Films
-- ==============================
CREATE TABLE Films (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_magasin INT NOT NULL,
    titre VARCHAR(100) NOT NULL,
    genre VARCHAR(50) NOT NULL,
    resume VARCHAR(255),
    disponible BOOLEAN NOT NULL DEFAULT TRUE,
    FOREIGN KEY (id_magasin) REFERENCES Magasins(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);
 
-- ==============================
-- TABLE: Locations
-- ==============================
CREATE TABLE Locations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_membre INT NOT NULL,
    id_film INT NOT NULL,
    id_magasin INT NOT NULL,
    date_location TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    date_retour TIMESTAMP NOT NULL,
    FOREIGN KEY (id_membre) REFERENCES Membres(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    FOREIGN KEY (id_film) REFERENCES Films(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    FOREIGN KEY (id_magasin) REFERENCES Magasins(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
);