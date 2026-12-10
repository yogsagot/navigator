# Guida di Navigator

Navigator è una ricreazione del gestore di file a due pannelli DOS Navigator per i terminali moderni. Queste pagine
sono il suo manuale: gli stessi file sono ciò che `F1` mostra all'interno di Navigator.

## Per iniziare

Lo schermo ha in alto una barra dei menu, due [pannelli](panels.md) di file, sotto di essi una
[riga di comando](console.md), e sull'ultima riga una barra dei tasti che indica che cosa fanno i tasti funzione.
In un terminale che lo segnala, tenendo premuto `Alt`, `Ctrl` o `Shift` si vede che cosa fanno i tasti con quel
modificatore premuto.

| Tasto | Che cosa fa |
|---|---|
| `Tab` | Passa da un pannello all'altro |
| `Enter` | Entra in una directory o apre un file |
| `F3`, `F4` | [Visualizza](viewer.md) o [modifica](editor.md) il file |
| `F5`, `F6` | [Copia, oppure rinomina e sposta](file-operations.md#copia-e-spostamento) |
| `F7` | Crea una directory |
| `F8` | Elimina |
| `F10` | Apre il menu |
| `Ctrl+O` | Mostra la [console](console.md) dietro le finestre |
| `Alt+X` | Esce |
| `F1` | Guida su quello che stai facendo; vedi [Guida alla guida](help.md) |

Ogni comando si trova nei menu, con il suo tasto accanto. `Alt+Shift+P` trova un comando digitando parte del suo
nome.

![Il menu File aperto sotto la barra dei menu, ogni comando con il suo tasto](shots/file-menu.svg)

## Indice

File e directory:

- [Pannelli](panels.md): spostarsi, viste, ordinamento, marcatura, il pannello informazioni, colonne, il filtro,
  trovare file e duplicati, file elenco
- [Operazioni sui file](file-operations.md): copiare e spostare, rinominare, eliminare, annullare, attributi,
  collegamenti, dividere e unire, UU, checksum, conversione del testo, aprire con un'altra applicazione,
  stampare
- [Archivi](archives.md): i formati, aprire, verificare, creare un archivio ed estrarre da esso
- [Confronto](compare.md): directory, la finestra Sincronizza, due file
- [Alberi di directory](trees.md): l'albero accanto a un pannello, cambiare directory, la finestra dell'albero
- [Luoghi diversi dal disco](drives.md): archivi, server, container, volumi, immagini disco, il Cestino
- [Lavorare come root](as-root.md): fare ciò per cui non hai i permessi, e l'accesso root
- [Connessioni](connections.md): il gestore delle connessioni, password, chiavi host, inoltro delle porte,
  connessioni salvate
- [Segnalibri](bookmarks.md): l'elenco e i suoi tasti

Guardare i file e modificarli:

- [Il visore](viewer.md): i suoi tasti, aprire un file, pagine, PDF e immagini, cercare, filtrare le righe,
  l'albero dei dati, le tabelle
- [L'editor](editor.md): i suoi tasti, aprire un file, blocchi, trova e sostituisci, andare a una riga, margini,
  evidenziazione della sintassi
- [Macro](macros.md): tasti registrati, e le macro dell'editor

Lavorare con Navigator:

- [La riga di comando e la console](console.md): eseguire comandi, finestre di comando, le cronologie
- [Avviare Navigator](command-line.md): le opzioni del comando `nav`
- [Finestre](windows.md): spostarsi tra le finestre, due viste dello stesso testo, operazioni in background,
  salvare il desktop, l'elenco delle finestre, la tavolozza dei comandi
- [Finestre di dialogo](dialogs.md): i loro tasti, e scegliere un file
- [Copia e incolla](clipboard.md): i tasti, gli strumenti degli appunti, e che cosa ne fa ogni terminale
- [Impostazioni](settings.md): ogni pagina di Opzioni > Impostazioni
- [Tasti e colori](customizing.md): assegnazione tasti, i colori di un tema
- [Il menu utente e le associazioni dei file](user-menu.md)
- [Plugin](plugins.md): abilitarli, disabilitarli, installarli e rimuoverli, il catalogo, `nav plugin`

Strumenti:

- [La calcolatrice](calculator.md): le sue quattro facce, espressioni e tasti
- [Utilità](utilities.md): l'ambiente, le informazioni di
  sistema, il calendario, la tabella dei caratteri, SmartPad, il menu di sistema
- [Il gioco](game.md): i suoi tasti, la Top Ten, la sua configurazione

- [Guida alla guida](help.md): la guida dove ti trovi, e i tasti di questa finestra
