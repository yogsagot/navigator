# Elenco dei processi

*Utilità > Plugin > Elenco processi* mostra i processi in esecuzione.

![La finestra Elenco processi: otto processi con il loro utente, stato, quota di CPU, memoria e comando](shots/process-list.svg)

| Tasto | Cosa fa |
|---|---|
| Digitare, `F4` | Filtra l'elenco ai processi il cui comando, nome, utente o numero contiene il testo; `Esc` lo svuota |
| `Ctrl+T` | Mostra i processi come albero di genitori e figli |
| `Ctrl+H` | Mostra solo i tuoi processi |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Ordinano per numero, utente, stato, carico di CPU, memoria, comando |
| `Left`, `Right` | Scorrono i comandi lunghi |
| `F3` | Mostra i dettagli di un processo |
| `F7` | Invia un segnale a tua scelta |
| `F8`, `Del` | Terminano il processo, dopo averlo chiesto |
| `Ctrl+R` | Rilegge l'elenco |

Un clic sul titolo di una colonna ordina in base a essa. Quando un segnale viene rifiutato per mancanza di permessi
ti viene offerto di inviarlo come root.

## Monitor di sistema

*Utilità > Plugin > Monitor di sistema* mostra il carico su ciascun processore, la memoria e lo swap in uso, e le
temperature e le velocità delle ventole che la macchina riporta.

![La finestra Monitor di sistema: una barra per ogni processore, memoria e swap, e due temperature](shots/system-monitor.svg)
