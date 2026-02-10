# NBA Tickets - Gestione Biglietti Partite NBA

Questo progetto è una web app Flask per la gestione dei biglietti delle partite NBA, connessa a un database MySQL.

## Requisiti
- Python 3.11+
- [uv](https://github.com/astral-sh/uv) (per la gestione dei pacchetti)
- MySQL server

## Installazione
1. Clona questa repository o copia i file nel tuo ambiente.
2. Assicurati di avere `uv` installato:
   ```bash
   pip install uv
   ```
3. Installa le dipendenze:
   ```bash
   uv init
   uv add flask mysql-connector-python
   ```

## Configurazione Database
1. Avvia il server MySQL.
2. Esegui lo script `db.sql` per creare il database e le tabelle:
   ```bash
   mysql -u root -p < db.sql
   ```
   (La password di default è `pass`, puoi modificarla in `app.py` se necessario)

## Avvio dell'applicazione

```bash
uv run python3 app.py
```

L'app sarà disponibile su [http://localhost:5000](http://localhost:5000)

## Note
- Tutto il codice e i commenti sono in italiano.
- Puoi espandere l'app aggiungendo nuove route e funzionalità secondo le tue esigenze.
