# Casseforti

Il plugin delle casseforti apre casseforti cifrate in un pannello: voi date la password, e il pannello mostra i file
contenuti, decifrati, su cui lavorare come in qualsiasi directory. Chiudere la cassaforte la richiude a chiave.

| Tipo | Che cos'è una cassaforte | Che cosa serve |
|---|---|---|
| gocryptfs | Una directory che contiene `gocryptfs.conf` | `gocryptfs` e FUSE |
| CryFS | Una directory che contiene `cryfs.config` | `cryfs` e FUSE |
| VeraCrypt | Un file di volume, `.hc` (o `.tc` di TrueCrypt) | `veracrypt`, e il permesso di montare (lo chiede tramite sudo) |

Un tipo il cui programma non è installato dice che cosa installare.

## Apertura

- `Enter` sul `gocryptfs.conf` o sul `cryfs.config` di una cassaforte, o su un volume VeraCrypt.
- `Disco > Plugin > Casseforti cifrate > Apri cassaforte...`: la cassaforte sotto il cursore, o la directory della
  cassaforte in cui si trova il pannello.
- *Apri cassaforte...* nel menu del tasto destro di una cassaforte (sotto *Plugin*).

La password viene chiesta in una finestra (di nuovo, se era errata) e passata allo strumento in modo riservato: non
compare mai su una riga di comando che altri utenti potrebbero vedere. La cassaforte viene aperta in una directory
privata di Navigator, e il pannello ci va. Le casseforti aperte sono elencate nell'elenco di `Alt+F1`/`Alt+F2`.

## Chiusura

`Disco > Plugin > Casseforti cifrate > Chiudi cassaforte` chiude la cassaforte in cui si trova il pannello (o chiede
quale, quando ne sono aperte diverse), e *Chiudi tutte* le chiude tutte. Ogni pannello al suo interno torna prima alla
directory in cui si trova la cassaforte, così che niente la tenga aperta; una cassaforte ancora occupata per un momento
viene ritentata.

Quando Navigator termina, le casseforti che ha aperto vengono chiuse. Una cassaforte lasciata aperta da una sessione che
non è terminata normalmente viene sistemata all'avvio successivo.

## Impostazioni

In `navigator.ini`, sotto `[plugin_vaults]`:

| Impostazione | Che cosa fa |
|---|---|
| `enter_opens_vault` | `Enter` sul file di configurazione o sul volume di una cassaforte apre la cassaforte (attivato all'inizio); disattivato, `Enter` lo apre come qualsiasi file |
| `lock_on_exit` | Chiude le casseforti aperte quando Navigator termina (attivato all'inizio) |
