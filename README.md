# NBA Tickets Database

Progetto per il corso di **Basi di Dati**.

**Anno Accademico:** 2024-2025

**Autore:** Giovanni Norbedo

## Descrizione del Progetto

Questo repository contiene la progettazione e l'implementazione di una base di dati relazionale destinata a supportare il backend di un'applicazione per la vendita di biglietti per partite NBA.

Il sistema è progettato per gestire l'intero ciclo di vita della vendita dei biglietti, dalla definizione dei calendari delle partite alla gestione degli acquisti da parte degli utenti, garantendo l'integrità dei dati tramite vincoli complessi e automazioni.

## Struttura e Funzionalità

Il database modella e gestisce le seguenti entità principali:

* **Utenti:** Gestione profili e storico acquisti.
* **Partite:** Calendario eventi con gestione squadre (Casa/Trasferta) e orari.
* **Stadi:** Gestione location, indirizzi e vincoli di capacità massima.
* **Biglietti & Acquisti:** Sistema transazionale con calcolo automatico degli importi e assegnazione posti.
* **Squadre & Giocatori:** Roster completi, ruoli e numeri di maglia univoci.
* **Intrattenimento:** Gestione degli spettacoli (pre/post partita) associati agli eventi.

## Caratteristiche Tecniche

Il progetto è sviluppato in **SQL** (compatibile con MariaDB/MySQL) e include:

* **Progettazione Concettuale e Logica:** Diagrammi ERD ristrutturati e normalizzazione fino alla **3NF**.
* **Stored Procedures:** Per analisi statistiche (es. *Top 5 stadi per affluenza*) e operazioni di data retrieval.
* **Triggers:**
    * Verifica della capienza dello stadio prima dell'emissione di un biglietto.
    * Prevenzione sovrapposizione partite nello stesso stadio (controllo su timestamp e durata).
* **User Defined Functions (UDF):** Calcolo dinamico del totale acquisto basato sui singoli biglietti.
* **Views:** Viste denormalizzate per la consultazione rapida dei dettagli di acquisto.
