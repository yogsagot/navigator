# Tasti e colori

## Assegnazione tasti

*Opzioni > Configurazione > Assegnazione tasti* cambia quale tasto fa che cosa. I tasti sono elencati in sezioni,
una per ogni luogo in cui agiscono: ovunque, il gestore di file, l'editor, il visore, le finestre di dialogo e così
via.

![La finestra Assegnazione tasti: le sezioni a sinistra, i comandi di una sezione con i loro tasti, e i pulsanti a destra](shots/key-bindings.svg)

Scegli un comando e premi il tasto che vuoi assegnargli.

*Salva* scrive l'intero insieme in un file, e *Carica* ne legge uno. Navigator include quattro insiemi: il suo
predefinito, e insiemi sul modello di WordStar, DOS Navigator 1.51 ed Emacs.

Le assegnazioni sono conservate in `keybindings.ini` nella directory di configurazione. I tasti che spostano il
cursore negli elenchi e nel testo sono fissi.

## Colori

*Opzioni > Colori* cambia i colori del tema in uso.

![La finestra Colori: il gruppo del pannello file scelto, le sue voci, i colori di primo piano e di sfondo, gli attributi e un esempio del testo](shots/colors.svg)

- *Gruppo* e *Voce* scelgono che cosa colorare.
- *Primo piano* e *Sfondo* scelgono tra i sedici colori; le righe accanto accettano qualsiasi colore, come nome o
  come `#rrggbb`.
- Le cinque caselle impostano grassetto, attenuato, corsivo, sottolineato e inverso. Una casella che mostra `?`
  lascia l'attributo come la voce lo eredita.

Lo schermo si aggiorna mentre cambi le cose. *OK* conserva le modifiche per questo tema; *Annulla* rimette tutto
com'era.

*Salva tavolozza* salva i colori come un tema tuo, che `--theme` e *Carica tavolozza* poi trovano. *Carica
tavolozza* prende i colori di un altro tema.

Per usare un altro tema, avvia Navigator con `--theme NAME`; `--list-themes` li elenca.
