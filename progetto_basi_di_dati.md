---
title: \textbf{Progetto di Basi di Dati}
subtitle: "Università degli Studi di Trieste"
author: "Giovanni Norbedo"
date: "2024-2025"
toc: true
toc-depth: 1
numbersections: true
---

\newpage

# Introduzione

Si intende realizzare una base di dati per supportare un'applicazione dedicata alla vendita di biglietti per partite NBA. Il sistema consentirà agli utenti registrati di acquistare biglietti per specifiche partite, ognuna delle quali si svolge in uno stadio ed è disputata da due squadre (casa e trasferta). Le partite possono includere spettacoli di intrattenimento associati. Il database gestirà inoltre informazioni su squadre, giocatori e stadi.

# Requisiti

La base di dati è progettata per gestire in modo completo l’applicazione di vendita dei biglietti per partite NBA, coprendo tutti gli aspetti rilevanti legati agli utenti, agli eventi sportivi e agli elementi di intrattenimento associati. Gli **utenti** dell’applicazione, identificati dall'indirizzo email, forniscono al momento della registrazione informazioni personali come nome, cognome, email, numero di telefono e i propri dati di pagamento. Ogni utente può acquistare uno o più **biglietti**, identificati da un codice univoco, ciascuno dei quali è collegato a una partita specifica. Il biglietto memorizza informazioni come il prezzo, il settore dello stadio in cui si trova il posto. Un **acquisto** può comprendere uno o più biglietti ed è associato a un utente, ha un metodo, un importo, una data e un'ora.

Le **partite** sono identificate da un codice e includono dati relativi a data, ora, stadio in cui si svolgono e squadre partecipanti, distinguendo tra squadra di casa e squadra ospite. Ogni partita può inoltre essere arricchita da uno o più **spettacoli** di intrattenimento, che possono svolgersi prima, durante o dopo la partita stessa. Ogni spettacolo è descritto da un codice identificativo, un nome, un tipo (come musica o danza) e un orario specifico. Gli **stadi**, dove si tengono le partite, sono identificati dal loro nome hanno indirizzo e capacità massima di posti a sedere come attributi.

Le **squadre** sono entità identificate da un codice univoco e un nome. Le squadre sono composte da **giocatori**, ciascuno identificato da un proprio codice univoco. Di ogni giocatore vengono registrati nome, cognome, ruolo in campo, numero di maglia e la squadra di appartenenza.

# Glossario dei Termini


| **Termine** | **Definizione**                                                             | **Sinonimi**        | **Collegamenti**                       |
| ------------- | --------------------------------------------------------------------------- | ------------------- | -------------------------------------- |
| Utente      | Persona registrata sull'app che può acquistare biglietti                    | Cliente, Spettatore | Biglietto                              |
| Biglietto   | Documento che consente l’accesso a una partita NBA                          | Ticket              | Utente, Partita                        |
| Acquisto    | Transazione legata all’acquisto di uno o più biglietti                      | Pagamento           | Utente, Biglietto                      |
| Partita     | Evento sportivo tra due squadre NBA                                         |                     | Squadra, Stadio, Spettacolo, Biglietto |
| Squadra     | Team NBA partecipante a una partita                                         | Team                | Giocatore, Partita                     |
| Giocatore   | Membro di una squadra, con informazioni personali e sportive                |                     | Squadra                                |
| Spettacolo  | Evento di intrattenimento collegato a una partita (es. musicale, artistico) | Esibizione, Show    | Partita                                |
| Stadio      | Struttura in cui si svolge una partita                                      | Arena               | Partita                                |

\newpage 

# Diagramma Entity-Relationship

![Diagramma Entity-Relationship](./erd.png)

\newpage

# Dizionario dei Dati


| Entità     | Descrizione                                     | Identificatore | Attributi                                |
| ---------- | ----------------------------------------------- | -------------- | ---------------------------------------- |
| Utente     | Persona che utilizza l’app e acquista biglietti | email          | nome, cognome, telefono, dati\_pagamento |
| Biglietto  | Documento che consente l’accesso a una partita  | biglietto\_id  | prezzo, settore, posto                   |
| Partita    | Evento sportivo NBA con due squadre             | partita\_id    | data, ora, stato                         |
| Stadio     | Luogo dove si gioca la partita                  | nome           | indirizzo, capacità                      |
| Spettacolo | Evento di intrattenimento legato alla partita   | spettacolo\_id | nome, tipo, orario                       |
| Squadra    | Squadra NBA che partecipa alle partite          | nome           | logo\_url, allenatore                    |
| Giocatore  | Atleta che fa parte di una squadra              | giocatore\_id  | nome, cognome, ruolo, numero\_maglia     |


| Relationship       | Descrizione                                      | Componenti          | Attributi       |
| ------------------ | ------------------------------------------------ | ------------------- | --------------- |
| Acquisto           | Collegamento dell'utente che compra un biglietto | utente, biglietto   | metodo, importo, timestamp |
| Riferimento        | Associazione del biglietto con la partita        | biglietto, partita  | -               |
| Luogo              | Indica lo stadio dove si gioca la partita        | partita, stadio     | -               |
| Squadra\_Casa      | Squadra in casa di una partita                   | partita, squadra    | -               |
| Squadra\_Trasferta | Squadra in trasferta di una partita              | partita, squadra    | -               |
| Inclusione         | Spettacoli associati alla partita                | partita, spettacolo | -               |
| Appartenenza       | Composizione della squadra                       | squadra, giocatore  | -               |

# Tavola dei Volumi


| Concetto           | Tipo | Volume Stimato | Note                                                          |
| ------------------ | ---- | -------------- | ------------------------------------------------------------- |
| Utenti             | E    | 1.000.000+     | Stima basata su app simili e potenziale di mercato globale    |
| Biglietti          | E    | 22.000.000     | Totale biglietti venduti nella stagione NBA 2023-24           |
| Partite            | E    | 1.230          | 30 squadre × 41 partite casalinghe ciascuna                   |
| Stadi              | E    | 30             | Ogni squadra NBA ha un proprio stadio                         |
| Spettacoli         | E    | 3.000+         | Stima basata su eventi pre-partita, intervallo e post-partita |
| Squadre            | E    | 30             | Una per ogni franchigia NBA                                   |
| Giocatori          | E    | 450+           | Circa 15 giocatori per squadra × 30 squadre                   |
| Acquisto           | R    | 15.000.000     | Ogni acquisto corrisponde a uno o più biglietti acquistati    |
| Squadra\_Casa      | R    | 1.230          | Ogni partita ha una squadra di casa                           |
| Squadra\_Trasferta | R    | 1.230          | Ogni partita ha una squadra in trasferta                      |

\newpage

# Vincoli Non Espressibili Graficamente

* Il numero totale di biglietti venduti per una partita non può superare la capacità massima dello stadio dove si svolge la partita.
* Gli orari degli spettacoli associati a una partita devono essere compatibili con l’orario della partita stessa (es. nessuno spettacolo può iniziare dopo la fine della partita).
* Un biglietto non può essere acquistato più volte.
* All’interno della stessa squadra, ogni numero di maglia deve essere univoco tra i giocatori.

# Operazioni


| Operazione                                                                        | Tipo        | Frequenza Stimata                                           |
| --------------------------------------------------------------------------------- | --------------------- | ----------------------------------------------------------- |
| Registrazione di un nuovo utente                                                  | Interattiva | Diverse centinaia/giorno nelle fasi di picco                |
| Acquisto di uno o più biglietti da parte di un utente registrato                  | Interattiva | Decine di migliaia/giorno nei periodi attivi                |
| Visualizzazione dettagli partite                                                  | Interattiva | Moltissime volte al giorno, soprattutto prima degli eventi  |
| Visualizzazione biglietti acquistati da un utente                                 | Interattiva | Più volte al giorno per utente                              |
| Consultazione elenco spettacoli associati a una partita                           | Interattiva | Diverse volte al giorno                                     |
| Inserimento di una nuova partita nel sistema                                      | Interattiva | 1.000+ volte all’anno (durante la programmazione stagione)  |
| Inserimento o aggiornamento dati di squadre o giocatori                           | Interattiva | 1-2 volte a settimana (in stagione)                         |
| Inserimento di un nuovo spettacolo associato a una partita                        | Interattiva | Qualche volta a settimana                                   |
| Calcolo percentuale biglietti venduti rispetto alla capienza dello stadio         | Batch       | 1 volta per ogni partita (quindi circa 1.230/anno)          |
| Estrazione delle email degli utenti che hanno acquistato biglietti                | Batch       | 1 volta a settimana                                         |
| Raggruppamento partite per tipo di spettacolo associato                           | Batch       | 4 volte all’anno                                            |
| Identificazione top 5 stadi con affluenza percentuale maggiore                    | Batch       | 1 volta all’anno                                            |
| Validazione orari spettacoli rispetto agli orari delle partite                    | Trigger     | Al salvataggio o modifica di uno spettacolo                 |
| Controllo del numero di biglietti emessi rispetto alla capienza dello stadio      | Trigger     | Al momento dell’inserimento di un nuovo biglietto           |
| Verifica unicità numero maglia all’interno della stessa squadra                   | Trigger     | Al momento dell’inserimento o aggiornamento di un giocatore |

\newpage

# Analisi e ristrutturazione

Usare chiavi naturali (es. email, nome) come identificatori principali crea problemi di stabilità (possono cambiare), performance (join su stringhe più lenti) e consistenza. La soluzione è adottare chiavi surrogate numeriche (es. utente_id, squadra_id) come primary key, mantenendo però gli attributi naturali con vincoli UNIQUE per garantire unicità e integrità dei dati.

Invece di usare due relazioni separate per squadra casa e trasferta, si crea una tabella unica "Partecipazione" con partita_id, squadra_id e ruolo ('casa' o 'trasferta'). Così si semplificano le query, si evita ridondanza e si garantisce che ogni partita abbia esattamente due squadre con ruoli distinti.

Si unificano data e ora in un unico campo "timestamp" per Partita e Spettacolo, semplificando gestione e ordinamenti. Si aggiunge l’attributo durata_minuti per entrambi, necessario per controllare la sovrapposizione degli eventi.

L’indirizzo dello Stadio resta un singolo campo testo, evitando di scomporlo in più attributi. Questo semplifica il modello, poiché non serve una ricerca dettagliata sugli elementi dell’indirizzo per l’applicazione prevista.

L'acquisto, inizialmente concepito come una semplice relazione, viene promosso a entità a sé stante. Questo passaggio è fondamentale perché un acquisto ha attributi propri e raggruppa più biglietti. Quindi creo una relazione "appartenenza" che diventerà la tabella `Acquisto_Biglietto`.

L'importo di un acquisto non viene più memorizzato direttamente nella tabella Acquisto perché è ricavabile in modo preciso e coerente come somma dei prezzi dei biglietti associati, tramite la funzione `CalcolaImportoAcquisto`.

Si utilizzerà il tipo DECIMAL per i valori monetari per evitare imprecisioni, e il tipo ENUM per attributi con un insieme fisso di valori (es. ruolo del giocatore, tipo di spettacolo), che in MariaDB è più efficiente in termini di spazio rispetto a un VARCHAR.

La clausola ON DELETE CASCADE verrà usata dove appropriato (es. la cancellazione di una Partita eliminerà i biglietti associati), mentre si userà ON DELETE RESTRICT (il comportamento predefinito) per impedire operazioni che lascerebbero il database in uno stato inconsistente, come la cancellazione di una Squadra se questa ha ancora delle partite in programma.

È opportuno rimuovere i `dati_pagamento` dalla tabella `Utente` poiché la gestione delle informazioni sensibili di pagamento è affidata a servizi esterni specializzati e conformi agli standard di sicurezza.

Lo schema garantisce ruoli unici per squadra in ogni partita ma non assicura che ogni partita abbia esattamente due squadre distinte, è un vincolo complesso che verrà gestito a livello applicativo o tramite trigger.

\newpage

# Diagramma E-R Ristrutturato

![Diagramma E-R Ristrutturato](./erd_ristrutturato.png)


\newpage

# Passaggio al Modello Relazionale

## Utente


| Attributo  | Tipo                            | Note                    |
| ---------- | ------------------------------- | ----------------------- |
| utente\_id | INT AUTO\_INCREMENT PRIMARY KEY | PK                      |
| email      | VARCHAR(255) UNIQUE NOT NULL    | Identificatore naturale |
| nome       | VARCHAR(100) NOT NULL           |                         |
| cognome    | VARCHAR(100) NOT NULL           |                         |
| telefono   | VARCHAR(20) UNIQUE NULL         |                         |

## Squadra


| Attributo   | Tipo                            | Note                                                         |
| ----------- | ------------------------------- | ------------------------------------------------------------ |
| squadra\_id | INT AUTO\_INCREMENT PRIMARY KEY | PK                                                           |
| nome        | VARCHAR(100) UNIQUE NOT NULL    | Nome univoco squadra                                         |
| logo\_url   | VARCHAR(255) NULL               | URL opzionale del logo, un'immagine esterna per usi grafici. |
| allenatore  | VARCHAR(100) NULL               |                                                              |

## Giocatore


| Attributo                            | Tipo                                                             | Note                                      |
| ------------------------------------ | ---------------------------------------------------------------- | ----------------------------------------- |
| giocatore\_id                        | INT AUTO\_INCREMENT PRIMARY KEY                                  | PK                                        |
| squadra\_id                          | INT NOT NULL                                                     | FK verso Squadra (Appartenenza)           |
| nome                                 | VARCHAR(100) NOT NULL                                            |                                           |
| cognome                              | VARCHAR(100) NOT NULL                                            |                                           |
| ruolo                                | ENUM('playmaker','guardia','ala','ala grande','centro') NOT NULL | Ruolo in campo, ENUM                      |
| numero\_maglia                       | INT NOT NULL                                                     | Numero maglia unico per squadra           |
| UNIQUE (squadra\_id, numero\_maglia) |                                                                  | Vincolo unicità numero maglia per squadra |

## Stadio


| Attributo  | Tipo                            | Note                   |
| ---------- | ------------------------------- | ---------------------- |
| stadio\_id | INT AUTO\_INCREMENT PRIMARY KEY | PK                     |
| nome       | VARCHAR(100) UNIQUE NOT NULL    | Nome unico stadio      |
| indirizzo  | VARCHAR(255) NOT NULL           |                        |
| capacita   | INT NOT NULL                    | Capacità massima posti |

\newpage

## Partita


| Attributo      | Tipo                            | Note                      |
| -------------- | ------------------------------- | ------------------------- |
| partita\_id    | INT AUTO\_INCREMENT PRIMARY KEY | PK                        |
| stadio\_id     | INT NOT NULL                    | FK verso Stadio           |
| timestamp      | DATETIME NOT NULL               | Data e ora inizio partita |
| durata\_minuti | INT NOT NULL                    | Durata partita            |

## Partita_Squadra


| Attributo                              | Tipo                                            | Note                              |
| -------------------------------------- | ----------------------------------------------- | --------------------------------- |
| partita\_id                            | INT NOT NULL                                    | FK verso Partita                  |
| squadra\_id                            | INT NOT NULL                                    | FK verso Squadra                  |
| ruolo                                  | ENUM('casa','trasferta') NOT NULL               | Ruolo della squadra nella partita |
| PRIMARY KEY (partita\_id, squadra\_id) |                                                 |                                   |
| UNIQUE (partita\_id, ruolo)            | Per assicurare una squadra casa e una trasferta |                                   |

## Spettacolo


| Attributo      | Tipo                                    | Note                         |
| -------------- | --------------------------------------- | ---------------------------- |
| spettacolo\_id | INT AUTO\_INCREMENT PRIMARY KEY         | PK                           |
| partita\_id    | INT NOT NULL                            | FK verso Partita             |
| nome           | VARCHAR(100) NOT NULL                   | Nome spettacolo              |
| tipo           | ENUM('musica','danza','altro') NOT NULL | Tipo spettacolo              |
| timestamp      | DATETIME NOT NULL                       | Data e ora inizio spettacolo |
| durata\_minuti | INT NOT NULL                            | Durata spettacolo            |

## Biglietto


| Attributo                           | Tipo                            | Note                        |
| ----------------------------------- | ------------------------------- | --------------------------- |
| biglietto\_id                       | INT AUTO\_INCREMENT PRIMARY KEY | PK                          |
| partita\_id                         | INT NOT NULL                    | FK verso Partita            |
| prezzo                              | DECIMAL(10,2) NOT NULL          | Prezzo biglietto            |
| settore                             | VARCHAR(50) NOT NULL            | Settore stadio              |
| posto                               | VARCHAR(20) NOT NULL            | Posto specifico nel settore |
| UNIQUE (partita_id, settore, posto) |                                 | Unicità del biglietto       |

\newpage

## Acquisto


| Attributo    | Tipo                                                        | Note                |
| ------------ | ----------------------------------------------------------- | ------------------- |
| acquisto\_id | INT AUTO\_INCREMENT PRIMARY KEY                             | PK                  |
| utente\_id   | INT NOT NULL                                                | FK verso Utente     |
| metodo       | ENUM('carta\_credito','paypal','bonifico','altro') NOT NULL | Metodo di pagamento |
| timestamp    | DATETIME NOT NULL                                           | Data e ora acquisto |

## Acquisto\_Biglietto (associazione n a n tra acquisto e biglietto)


| Attributo                                 | Tipo         | Note               |
| ----------------------------------------- | ------------ | ------------------ |
| acquisto\_id                              | INT NOT NULL | FK verso Acquisto  |
| biglietto\_id                             | INT NOT NULL | FK verso Biglietto |
| PRIMARY KEY (acquisto\_id, biglietto\_id) |              |                    |


# Creazione Database

```sql
CREATE DATABASE IF NOT EXISTS nba_tickets;
USE nba_tickets;

CREATE TABLE Utente (
    utente_id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    nome VARCHAR(100) NOT NULL,
    cognome VARCHAR(100) NOT NULL,
    telefono VARCHAR(20) UNIQUE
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
    UNIQUE (partita_id, settore, posto),
    FOREIGN KEY (partita_id) 
    REFERENCES Partita(partita_id) 
    ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE Acquisto (
    acquisto_id INT AUTO_INCREMENT PRIMARY KEY,
    utente_id INT NOT NULL,
    metodo ENUM('carta_credito','paypal','bonifico','altro') NOT NULL,
    timestamp DATETIME NOT NULL,
    FOREIGN KEY (utente_id) 
    REFERENCES Utente(utente_id) 
    ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE Acquisto_Biglietto (
    acquisto_id INT NOT NULL,
    biglietto_id INT NOT NULL UNIQUE,
    PRIMARY KEY (acquisto_id, biglietto_id),
    FOREIGN KEY (acquisto_id) 
    REFERENCES Acquisto(acquisto_id) 
    ON DELETE CASCADE ON UPDATE CASCADE,
    FOREIGN KEY (biglietto_id) 
    REFERENCES Biglietto(biglietto_id) 
    ON DELETE RESTRICT ON UPDATE CASCADE
);
```

\newpage

# Schema Logico

![Schema Logico](./schema_logico.png){ width=11cm }

\newpage

# Normalizzazione

Il modello rispetta tutte e tre le forme normali fondamentali per garantire un database ben strutturato.

In Prima Forma Normale (1NF), ogni campo contiene valori singoli e ogni record è univoco grazie a chiavi primarie solide.

La Seconda Forma Normale (2NF) è soddisfatta perché tutti gli attributi non chiave dipendono dall’intera chiave primaria, anche nelle tabelle con chiavi composte, evitando dipendenze parziali.

Infine, la Terza Forma Normale (3NF) elimina le dipendenze transitive separando correttamente le informazioni correlate in tabelle diverse, così ogni dato dipende solo dalla chiave primaria diretta, mantenendo il modello pulito, efficiente e privo di ridondanze inutili.

# Realizzazione delle operazioni

## Stored Procedures

### Estrazione delle email degli utenti che hanno acquistato biglietti per una determinata partita

```sql
DELIMITER //
CREATE PROCEDURE GetEmailPartita(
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
```

### Identificazione top 5 stadi con affluenza percentuale maggiore

```sql
DELIMITER //
CREATE PROCEDURE Top5StadiAffluenza()
BEGIN
    SELECT
        s.stadio_id,
        s.nome AS nome_stadio,
        ROUND(AVG(IFNULL(biglietti_venduti.percentuale, 0)), 2) 
        AS affluenza_media_percentuale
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
```

## View per vedere dettagliatamente gli acquisti

```sql
CREATE OR REPLACE VIEW acquisti_dettagliati AS
SELECT
    a.acquisto_id,
    u.email AS utente_email,
    u.nome AS utente_nome,
    u.cognome AS utente_cognome,
    a.metodo AS metodo_pagamento,
    a.timestamp AS data_acquisto,
    b.biglietto_id,
    b.settore,
    b.posto,
    b.prezzo AS prezzo_biglietto,
    p.partita_id,
    s.nome AS stadio,
    p.timestamp AS data_partita
FROM
    Acquisto a
    JOIN Utente u ON a.utente_id = u.utente_id
    JOIN Acquisto_Biglietto ab ON a.acquisto_id = ab.acquisto_id
    JOIN Biglietto b ON ab.biglietto_id = b.biglietto_id
    JOIN Partita p ON b.partita_id = p.partita_id
    JOIN Stadio s ON p.stadio_id = s.stadio_id
ORDER BY
    a.timestamp DESC, u.email, p.timestamp;
```

## Trigger

### Controllo del numero di biglietti emessi rispetto alla capienza dello stadio

```sql
DELIMITER //

CREATE TRIGGER CheckCapacitaStadio
BEFORE INSERT ON Biglietto
FOR EACH ROW
BEGIN
    DECLARE v_capacita_stadio INT;
    DECLARE v_biglietti_emessi INT;
    DECLARE v_stadio_id INT;

    SELECT stadio_id INTO v_stadio_id
    FROM Partita
    WHERE partita_id = NEW.partita_id;

    SELECT capacita INTO v_capacita_stadio
    FROM Stadio
    WHERE stadio_id = v_stadio_id;

    SELECT COUNT(*) INTO v_biglietti_emessi
    FROM Biglietto
    WHERE partita_id = NEW.partita_id;

    IF v_biglietti_emessi >= v_capacita_stadio THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 
        'Impossibile emettere un nuovo biglietto: '
        'la capacità massima dello stadio è stata raggiunta.';
    END IF;
END //

DELIMITER ;
```

### Impedire la sovrapposizione di partite nello stesso stadio considerando timestamp e durata

```sql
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
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 
        'Sovrapposizione di partite nello stesso stadio non consentita';
    END IF;
END //
DELIMITER ; 
```

## UDF per calcolare la somma dei prezzi dei biglietti di un acquisto

```sql
DELIMITER //
CREATE FUNCTION CalcolaImportoAcquisto(acquisto INT)
RETURNS DECIMAL(10,2)
DETERMINISTIC
READS SQL DATA
BEGIN
    DECLARE totale DECIMAL(10,2);

    SELECT
        IFNULL(SUM(b.prezzo), 0.00)
    INTO totale
    FROM
        Acquisto_Biglietto ab
    JOIN Biglietto b ON ab.biglietto_id = b.biglietto_id
    WHERE
        ab.acquisto_id = acquisto;

    RETURN totale;
END //
DELIMITER ;
```