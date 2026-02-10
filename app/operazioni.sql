-- 1. STORED PROCEDURE

-- SP1: Inserimento di una nuova partita
DELIMITER //
CREATE PROCEDURE InserisciPartita(
    IN p_stadio_id INT,
    IN p_timestamp DATETIME,
    IN p_durata_minuti INT
)
BEGIN
    INSERT INTO Partita (stadio_id, timestamp, durata_minuti)
    VALUES (p_stadio_id, p_timestamp, p_durata_minuti);
END //
DELIMITER ;

-- SP2: Estrazione delle email degli utenti che hanno acquistato biglietti per una determinata partita
DELIMITER //
CREATE PROCEDURE EstraiEmailAcquirentiPartita(
    IN p_partita_id INT
)
BEGIN
    SELECT DISTINCT u.email
    FROM Utente u
    JOIN Acquisto a ON u.utente_id = a.utente_id
    JOIN Acquisto_Biglietto ab ON a.acquisto_id = ab.acquisto_id
    JOIN Biglietto b ON ab.biglietto_id = b.biglietto_id
    WHERE b.partita_id = p_partita_id;
END //
DELIMITER ;

-- SP3: Aggiornamento dei dati di una squadra
DELIMITER //
CREATE PROCEDURE AggiornaSquadra(
    IN p_squadra_id INT,
    IN p_nome VARCHAR(100),
    IN p_logo_url VARCHAR(255),
    IN p_allenatore VARCHAR(100)
)
BEGIN
    UPDATE Squadra
    SET nome = p_nome,
        logo_url = p_logo_url,
        allenatore = p_allenatore
    WHERE squadra_id = p_squadra_id;
END //
DELIMITER ;

-- SP4: Identificazione top 5 stadi con affluenza percentuale maggiore
DELIMITER //
CREATE PROCEDURE Top5StadiAffluenza()
BEGIN
    SELECT
        s.stadio_id,
        s.nome AS nome_stadio,
        ROUND(AVG(IFNULL(biglietti_venduti.percentuale, 0)), 2) AS affluenza_media_percentuale
    FROM
        Stadio s
    JOIN (
        SELECT
            p.stadio_id,
            (COUNT(b.biglietto_id) * 100.0) / s.capacita AS percentuale
        FROM
            Partita p
        JOIN Stadio s ON p.stadio_id = s.stadio_id
        LEFT JOIN Biglietto b ON p.partita_id = b.partita_id
        GROUP BY
            p.partita_id, p.stadio_id, s.capacita
    ) AS biglietti_venduti ON s.stadio_id = biglietti_venduti.stadio_id
    GROUP BY
        s.stadio_id, s.nome
    ORDER BY
        affluenza_media_percentuale DESC
    LIMIT 5;
END //
DELIMITER ;

-- 2. VIEW

CREATE OR REPLACE VIEW percentuale_biglietti_venduti AS
SELECT
    p.partita_id,
    s.nome AS nome_stadio,
    s.capacita,
    COUNT(b.biglietto_id) AS biglietti_venduti,
    ROUND((COUNT(b.biglietto_id) * 100.0) / s.capacita, 2) AS percentuale_venduti
FROM
    Partita p
    JOIN Stadio s ON p.stadio_id = s.stadio_id
    LEFT JOIN Biglietto b ON p.partita_id = b.partita_id
GROUP BY
    p.partita_id, s.nome, s.capacita;

-- 3. TRIGGER

-- TRIGGER1: Impedire l'acquisto multiplo dello stesso biglietto da parte dello stesso utente
DELIMITER //
CREATE TRIGGER ImpedisciAcquistoMultiplo
BEFORE INSERT ON Acquisto_Biglietto
FOR EACH ROW
BEGIN
    DECLARE v_count INT;
    SELECT COUNT(*) INTO v_count
    FROM Acquisto_Biglietto ab
    JOIN Acquisto a ON ab.acquisto_id = a.acquisto_id
    WHERE ab.biglietto_id = NEW.biglietto_id
      AND a.utente_id = (SELECT utente_id FROM Acquisto WHERE acquisto_id = NEW.acquisto_id);
    IF v_count > 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Acquisto multiplo dello stesso biglietto non consentito per lo stesso utente';
    END IF;
END //
DELIMITER ;

-- TRIGGER2: Verifica unicità del numero maglia all'interno della stessa squadra
-- (Già garantito da UNIQUE (squadra_id, numero_maglia) su Giocatore, ma aggiungiamo un trigger per messaggio personalizzato)
DELIMITER //
CREATE TRIGGER VerificaUnicitaNumeroMaglia
BEFORE INSERT ON Giocatore
FOR EACH ROW
BEGIN
    DECLARE v_count INT;
    SELECT COUNT(*) INTO v_count FROM Giocatore WHERE squadra_id = NEW.squadra_id AND numero_maglia = NEW.numero_maglia;
    IF v_count > 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Numero maglia già assegnato nella squadra';
    END IF;
END //
DELIMITER ;

-- TRIGGER3: Impedire la sovrapposizione di partite nello stesso stadio considerando timestamp e durata
DELIMITER //
CREATE TRIGGER ImpedisciSovrapposizionePartiteStadio
BEFORE INSERT ON Partita
FOR EACH ROW
BEGIN
    DECLARE v_count INT;
    SELECT COUNT(*) INTO v_count
    FROM Partita
    WHERE stadio_id = NEW.stadio_id
      AND (
        (NEW.timestamp < DATE_ADD(timestamp, INTERVAL durata_minuti MINUTE))
        AND
        (timestamp < DATE_ADD(NEW.timestamp, INTERVAL NEW.durata_minuti MINUTE))
      );
    IF v_count > 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Sovrapposizione di partite nello stesso stadio non consentita';
    END IF;
END //
DELIMITER ; 