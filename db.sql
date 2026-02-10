CREATE DATABASE IF NOT EXISTS nba_tickets;
USE nba_tickets;

CREATE TABLE Utente (
    utente_id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    nome VARCHAR(100) NOT NULL,
    cognome VARCHAR(100) NOT NULL,
    telefono VARCHAR(20)
);

CREATE TABLE Squadra (
    squadra_id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL UNIQUE,
    logo_url VARCHAR(255),
    allenatore VARCHAR(100)
);

CREATE TABLE Giocatore (
    giocatore_id INT AUTO_INCREMENT PRIMARY KEY,
    squadra_id INT NOT NULL,
    nome VARCHAR(100) NOT NULL,
    cognome VARCHAR(100) NOT NULL,
    ruolo ENUM('playmaker','guardia','ala','ala grande','centro') NOT NULL,
    numero_maglia INT NOT NULL,
    UNIQUE (squadra_id, numero_maglia),
    FOREIGN KEY (squadra_id) 
    REFERENCES Squadra(squadra_id) 
    ON DELETE RESTRICT ON UPDATE CASCADE
);

CREATE TABLE Stadio (
    stadio_id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL UNIQUE,
    indirizzo VARCHAR(255) NOT NULL,
    capacita INT NOT NULL
);

CREATE TABLE Partita (
    partita_id INT AUTO_INCREMENT PRIMARY KEY,
    stadio_id INT NOT NULL,
    timestamp DATETIME NOT NULL,
    durata_minuti INT NOT NULL,
    FOREIGN KEY (stadio_id) 
    REFERENCES Stadio(stadio_id) 
    ON DELETE RESTRICT ON UPDATE CASCADE
);

CREATE TABLE Partita_Squadra (
    partita_id INT NOT NULL,
    squadra_id INT NOT NULL,
    ruolo ENUM('casa','trasferta') NOT NULL,
    PRIMARY KEY (partita_id, squadra_id),
    UNIQUE (partita_id, ruolo),
    FOREIGN KEY (partita_id) 
    REFERENCES Partita(partita_id) 
    ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (squadra_id) 
    REFERENCES Squadra(squadra_id) 
    ON DELETE RESTRICT ON UPDATE CASCADE
);

CREATE TABLE Spettacolo (
    spettacolo_id INT AUTO_INCREMENT PRIMARY KEY,
    partita_id INT NOT NULL,
    nome VARCHAR(100) NOT NULL,
    tipo ENUM('musica','danza','altro') NOT NULL,
    timestamp DATETIME NOT NULL,
    durata_minuti INT NOT NULL,
    FOREIGN KEY (partita_id) 
    REFERENCES Partita(partita_id) 
    ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE Biglietto (
    biglietto_id INT AUTO_INCREMENT PRIMARY KEY,
    partita_id INT NOT NULL,
    prezzo DECIMAL(10,2) NOT NULL,
    settore VARCHAR(50) NOT NULL,
    posto VARCHAR(20) NOT NULL,
    FOREIGN KEY (partita_id) 
    REFERENCES Partita(partita_id) 
    ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE Acquisto (
    acquisto_id INT AUTO_INCREMENT PRIMARY KEY,
    utente_id INT NOT NULL,
    metodo ENUM('carta_credito','paypal','bonifico','altro') NOT NULL,
    importo DECIMAL(10,2) NOT NULL,
    timestamp DATETIME NOT NULL,
    FOREIGN KEY (utente_id) 
    REFERENCES Utente(utente_id) 
    ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE Acquisto_Biglietto (
    acquisto_id INT NOT NULL,
    biglietto_id INT NOT NULL,
    PRIMARY KEY (acquisto_id, biglietto_id),
    FOREIGN KEY (acquisto_id) 
    REFERENCES Acquisto(acquisto_id) 
    ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (biglietto_id) 
    REFERENCES Biglietto(biglietto_id) 
    ON DELETE RESTRICT ON UPDATE CASCADE
);