 Operazione                                                                        | Tipo        | Frequenza Stimata                                           |
| --------------------------------------------------------------------------------- | ----------- | ----------------------------------------------------------- |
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
| Impedimento acquisto multiplo dello stesso biglietto da parte dello stesso utente | Trigger     | Ad ogni tentativo di acquisto                               |
| Verifica unicità numero maglia all’interno della stessa squadra                   | Trigger     | Al momento dell’inserimento o aggiornamento di un giocatore |
