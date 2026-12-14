<!-- source: 224a1c60d88c -->
# Guide alla programmazione

Ogni guida ha poca prosa e molto codice. La prima volta leggile in ordine: ciascuna si basa sulle precedenti.
I nomi rimandano al [riferimento della libreria](../../reference/README.md).

## navkit: il nucleo dell'applicazione

1. [Panoramica](01-overview.md) -- i tre livelli, il repository, una prima applicazione
2. [Il ciclo degli eventi](02-event-loop.md) -- un solo ciclo asyncio, lotti, effetti, frame, task e thread
3. [Widget](03-widgets.md) -- geometria, disegno, focus, input, l'albero dei widget e il suo ciclo di vita
4. [Valori reattivi](04-reactive.md) -- `reactive`, `computed`, `effect` e i binding
5. [Eventi, comandi e tasti](05-events-commands-keys.md) -- emettere eventi, comandi, tabelle dei tasti, la barra
   dei tasti
6. [Fogli di stile](06-stylesheets.md) -- `.nss`, la cascata, le parti e le proprietà di stile

## navml: il markup e la libreria di widget

7. [Il linguaggio `.nml`](07-nml-syntax.md) -- un documento dall'inizio alla fine
8. [Componenti](08-components.md) -- le metà in markup e in Python, `navml build`, i mixin
9. [Finestre di dialogo e controlli](09-dialogs-and-controls.md) -- costruire una finestra di dialogo, eseguirla,
   leggerne la risposta
10. [Finestre e menu](10-windows-and-menus.md) -- il desktop, le finestre, la barra dei menu, i menu contestuali
11. [Widget da Python](11-widgets-from-python.md) -- creare, modificare, collegare, rimuovere e chiudere da codice
12. [Il database](12-database.md) -- modelli, query e documenti di modello
13. [Traduzione e testo da destra a sinistra](13-i18n.md) -- `tr`, i cataloghi, disegnare il testo in modo sicuro
    per il bidi

La [vetrina dei widget](widgets/README.md) ha una pagina per ogni widget condiviso: un'immagine, il markup, lo stesso
in Python, le sue proprietà e i suoi tasti.

## Navigator: il gestore di file

14. [Dentro Navigator](14-navigator-app.md) -- l'applicazione, i pannelli, i comandi, le impostazioni, le
    operazioni sui file, le unità
15. [Scrivere un plugin](15-plugins.md) -- un plugin da `plugin.toml` a un comando registrato
16. [Test](16-testing.md) -- eseguire un'applicazione senza schermo (headless) e verificarne il comportamento
17. [Estendere l'editor e il visore](17-editor-extensions.md) -- le estensioni dell'editor e i loro segni, i comandi
    sull'editor, i riquadri accanto al testo, il rendering come fa F3
