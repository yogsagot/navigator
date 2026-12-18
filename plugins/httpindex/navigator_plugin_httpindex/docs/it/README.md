# Directory HTTP

Il plugin Directory HTTP apre in un pannello l'elenco di una directory di un server web: le pagine che Apache, nginx, lighttpd, Caddy o `python -m http.server` producono da una directory, come il mirror di una distribuzione, i download di un server di build o la cartella condivisa di un collega. I loro file sono elencati come quelli di una directory. `F3` ne visualizza uno, `F5` copia i file fuori nell'altro pannello e `Enter` entra in una directory.

## Aprirne una

- `Utilità > Collegamento > Directory HTTP...`, o *Directory HTTP...* sotto *Collegamento* nell'elenco di
  `Alt+F1`/`Alt+F2`: digita l'indirizzo, come `https://mirror.example.org/pub/`.
- Sulla riga di comando all'avvio: `nav https://mirror.example.org/pub/`.

`Alt+H` (*Disconnetti*) la chiude, come fa con qualsiasi collegamento.

## Che cosa si vede

I nomi vengono dai link della pagina: ogni link a qualcosa in quella directory è una voce, e uno che termina con `/` è una directory. I link altrove, i link di ordinamento della pagina e la sua directory superiore sono esclusi. L'ora e la dimensione sono quelle che mostra la pagina. Molti server arrotondano la dimensione (`12K`), quindi le dimensioni nel pannello possono essere approssimative; la dimensione usata quando si visualizza o si copia è quella esatta del server.

`F3` legge un file grande un pezzo alla volta quando il server lo consente, così un file grande si apre subito. Altrimenti il file viene prima scaricato per intero. Non si può scrivere nulla: la copia nel pannello, l'eliminazione, la rinomina e la creazione di directory sono disattivate (in grigio).

## Password

Un server che chiede una password richiede un utente nell'indirizzo: `https://ann@files.example.org/private/`. Navigator chiede allora la password, e *Salva nel portachiavi* la conserva nel portachiavi del desktop. Viene inviata solo a quel server, e non passata ovunque il server reindirizzi.

Preferisci gli indirizzi `https://` per tutto ciò che richiede una password: su `http://` la password viaggia in chiaro.
