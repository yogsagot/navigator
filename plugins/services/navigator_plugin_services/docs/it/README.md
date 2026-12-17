# Servizi

*Utilità > Plugin > Servizi* elenca i servizi del sistema e li controlla, tramite systemd, OpenRC, runit o SysVinit.

![La finestra Servizi: sette unità con il loro stato e se partono all'avvio](shots/services.svg)

| Tasto | Cosa fa |
|---|---|
| `Enter` | Mostra i dettagli di un servizio |
| `F3` | Mostra il suo log, e lo segue |
| `F4` | Modifica la sua configurazione |
| `F5`, `F6`, `F7` | Avviano, riavviano, ricaricano |
| `F8`, `Del` | Arrestano, dopo averlo chiesto |
| `Ctrl+E`, `Ctrl+D` | Abilitano e disabilitano l'avvio al boot |
| `Ctrl+U` | Mostra i tuoi servizi |
| `Ctrl+A` | Mostra le unità di ogni tipo |
| `Ctrl+S` | Filtra l'elenco |
| `Ctrl+R` | Rilegge l'elenco |

Modificare un servizio di sistema di solito richiede root, che ti viene offerto.
