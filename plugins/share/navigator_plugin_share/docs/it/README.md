# Condivisione web

Il plugin di condivisione web invia file a un telefono, un tablet o un altro computer sulla stessa rete, senza cavi,
cloud o app: Navigator offre i file su una pagina web temporanea, e l'altro dispositivo la apre scansionando un codice
QR.

## Condividere

Selezionate dei file (e delle directory) e scegliete `Utilità > Plugin > Condivisione web...`, oppure
*Condividi in rete...* nel menu del tasto destro (sotto *Plugin*). Si apre una finestra con:

- un codice QR: scansionatelo con la fotocamera del telefono per aprire la pagina;
- l'indirizzo, da digitare nel browser di un altro computer (*Copia indirizzo* lo mette negli appunti);
- quante volte qualcosa è stato scaricato, nel titolo e accanto all'indirizzo.

La pagina elenca ciò che è condiviso: ogni file da scaricare, ogni directory come zip del suo contenuto e, se sono più
di uno, tutto in un unico zip. Chiudete la finestra, o premete *Interrompi*, per terminare la condivisione; termina
anche quando Navigator si chiude. Potete continuare a lavorare in Navigator mentre condivide.

## Che cosa è bene sapere sulla sicurezza

- L'indirizzo contiene un codice casuale. Un dispositivo senza di esso (o con un codice sbagliato) riceve
  *not found*, e non viene mai offerto nient'altro: solo ciò che avete selezionato, mai altri file del computer. Un
  collegamento dentro una directory condivisa che porta fuori da essa viene escluso dal suo zip.
- La condivisione è solo sulla rete locale, e dura solo finché la sua finestra è aperta.
- La pagina è semplice HTTP, non HTTPS: chiunque sulla stessa rete veda l'indirizzo potrebbe scaricare i file. Usatela
  su una rete di cui vi fidate (a casa, non sul Wi-Fi di un bar).
- Un firewall su questo computer può tenere fuori gli altri dispositivi: consentite la porta mostrata nell'indirizzo,
  oppure impostate una porta fissa (vedi sotto) e consentite quella.

## Ricevere file

Con `allow_upload` attivato, la pagina ha anche *Send files here* (inviate i file qui): i file inviati dal telefono
arrivano nella directory del pannello, con i loro nomi (numerati se il nome è già occupato), ciascuno non più grande
del limite. Disattivato all'inizio.

## Impostazioni

In `navigator.ini`, sotto `[plugin_share]`:

| Impostazione | Che cosa fa |
|---|---|
| `allow_upload` | La pagina accetta i file che le vengono inviati (disattivato all'inizio) |
| `max_upload_mib` | Il file più grande che si può inviare, in MiB (2048) |
| `address` | L'indirizzo su cui condividere; vuoto, l'indirizzo di questo computer sulla rete locale |
| `port` | La porta; 0 (all'inizio), una qualsiasi libera |

Il codice QR richiede il pacchetto Python `segno`; senza di esso la finestra mostra solo l'indirizzo.
