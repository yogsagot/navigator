# Il visore

`F3` mostra il file sotto il cursore senza modificarlo. Si apre subito, per quanto grande sia il file.

![Il visore su un file Python, con il testo colorato e la posizione nel file sulla cornice inferiore](shots/viewer.svg)

## Tasti

| Tasto | Cosa fa |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Scorrono |
| `F2` | Manda a capo le righe lunghe, o smette di farlo |
| `F4` | Passa tra testo, hex e dump |
| `F5` | Va a un indirizzo |
| `F6` | Cambia il filtro dei caratteri |
| `F7` | Cerca; `Shift+F7` cerca di nuovo, `Ctrl+F7` all'indietro |
| `Shift+F3` | Mostra un file Markdown, HTML o simile reso come pagina, oppure come sorgente |
| `Shift+F4` | Modifica il file |
| `Shift+F5` | Salva il file con un altro nome |
| `Shift+F6` | Sceglie la codifica con cui leggere il testo |
| `Ctrl+T` | Segue la fine di un file che sta crescendo |
| `Ctrl+G` | Mostra solo le righe che contengono un testo |
| `Alt+PgDn` | Elenca i file visti in precedenza |
| `Esc`, `F3` | Chiudono il visore |

![Lo stesso file in modalità hex: l'offset, i byte e i caratteri che rappresentano](shots/viewer-hex.svg)

Gli stessi comandi sono nel menu *Visualizza*, che si trova sulla barra dei menu mentre un visore è aperto.

In modalità hex puoi modificare i byte: digita cifre esadecimali sopra di essi, oppure premi `Tab` e digita
caratteri. `Shift+F2` scrive le modifiche nel file.

## Aprire un file

| Tasto o voce | Cosa fa |
|---|---|
| `F3`, *File > Visualizza > Com'è* | Mostra il file sotto il cursore nel modo più adatto al suo tipo, vedi sotto |
| `Alt+F3`, *File > Visualizza > Visore alternativo* | Lo mostra nel visore di Navigator, mai come tabella, come archivio o con il programma di `viewers.ini` |
| *File > Visualizza > Come testo*, *Come hex* | Apre il visore in modalità testo o hex |
| *File > Visualizza > Come database* | Apre un file dBase o SQLite come [tabella](#tabelle), qualunque sia il suo nome |
| *File > Visualizza > Come foglio di calcolo* | Apre un file CSV o TSV come tabella |
| *File > Visualizza > Apri* | Mostra un file scelto in un [riquadro di scelta file](dialogs.md#scegliere-un-file), senza bisogno del gestore di file |
| `Alt+PgDn` | Mostra un file dall'elenco dei file visti in precedenza |

`F3` apre un file dBase, SQLite o CSV come tabella ed entra in un archivio, come fa `Enter`. Altrimenti, se
`viewers.ini` indica un programma per il file, è quel programma a mostrarlo ([associazioni dei
file](user-menu.md#associazioni-dei-file)); se no, lo mostra il visore di Navigator. Con *Visore interno* non spuntato
nella pagina [Sistema](settings.md#sistema) delle impostazioni, `F3` esegue il programma di `viewers.ini`, altrimenti
`$PAGER`.

`F3` su una directory calcola la dimensione di tutto ciò che contiene.

## Cosa mostra in modo speciale

Alcuni file vengono mostrati come qualcosa di diverso dal loro testo. `Shift+F3`, o *Visualizza > Vista markup*, passa
da questa vista al testo del file stesso; un segno sulla cornice inferiore, come `{Markdown}`, appare barrato
mentre vedi il testo, e anche un clic su di esso fa passare dall'una all'altro.

![Un file Markdown mostrato come pagina: un titolo sottolineato, un paragrafo, un elenco puntato e una tabella, e {Markdown} sulla cornice inferiore](shots/markup-view.svg)

- **Markdown e HTML** sono mostrati come pagina: titoli, elenchi, tabelle, citazioni e blocchi
  di codice impaginati, e paragrafi distribuiti sulla larghezza della finestra. Il tuo terminale potrebbe aprire
  un collegamento sulla pagina. La ricerca con `F7` cerca nel testo del file stesso e mostra il punto sulla pagina.
- Con il [plugin](plugins.md) *documents*, anche **i file reStructuredText, EPUB, Word e OpenDocument** sono mostrati come pagina, e
  **un PDF** come il suo testo, pagina per pagina: le immagini contenute vengono omesse, e `F7` non trova il testo di
  un PDF, che è compresso all'interno del file.
- **L'arte ANSI** (`.ans`) è dipinta nei suoi colori, come la disegnava uno schermo DOS o una BBS: i blocchi e le
  linee della code page 437, i sedici colori VGA e i movimenti del cursore. `Shift+F3` mostra invece i suoi codici di
  escape.
- **Un'immagine** è disegnata come immagine su un terminale in grado di farlo, tramite il protocollo grafico di
  kitty o sixel. La maggior parte dei tipi di immagine richiede il pacchetto Python Pillow
  (`pip install navigator-fm[images]`); senza di esso si disegna solo un PNG su kitty. Altrove vengono mostrati i
  byte dell'immagine. `--graphics` sulla [riga di comando](command-line.md#colori-e-caratteri) dice cosa sa
  fare il terminale quando chiederglielo non funziona.
- **JSON, YAML, TOML, XML ed elenchi di proprietà** (property list) si aprono come testo, e `Shift+F3` li mostra
  come [albero dei dati](#lalbero-dei-dati).
- **I file dBase, SQLite e CSV** si aprono come [tabella](#tabelle) di record in una finestra a sé.

Un file più grande di 4 MB, o un'immagine più grande di 64 MB, viene mostrato come testo. Le impostazioni
[Tipi di visore](settings.md#tipi-di-visore) dicono quali tipi vengono mostrati in modo speciale, e con quali maschere
di file.

## Vista rapida

`Ctrl+Q` mostra il file sotto il cursore al posto dell'altro pannello, e segue il cursore mentre si sposta. `Tab`
porta la tastiera nella vista, dove funzionano i tasti del visore.

![La vista rapida al posto del pannello destro: il testo del file LICENSE sotto il cursore del pannello sinistro](shots/quick-view.svg)

## Ricerca

`F7` cerca nel file. `Shift+F7` cerca di nuovo e `Ctrl+F7` cerca all'indietro.

![Il riquadro Trova del visore: il testo, lo stesso testo come byte esadecimali, le opzioni e la direzione](shots/viewer-find.svg)

- *Cerca* è il testo da cercare. *Hex* è la stessa ricerca scritta come byte in cifre esadecimali; digita nella
  riga più adatta a ciò che cerchi.
- *Maiuscole/minuscole* distingue le lettere maiuscole dalle minuscole.
- *Parole intere* salta il testo quando fa parte di una parola più lunga.
- *Direzione*: *Avanti* verso la fine del file, o *Indietro* verso l'inizio.

La ricerca in un file grande mostra il suo avanzamento, e *Ferma*, `Esc` o `Enter` la interrompono.

## Vai a un indirizzo

`F5` in modalità hex chiede un *Indirizzo*, una posizione nel file scritta in esadecimale, e mostra il file da lì.

## Filtrare le righe

`Ctrl+G`, o *Visualizza > Filtra righe*, mostra solo le righe che contengono un testo.

![Il riquadro Filtra righe: il testo error e le opzioni Espressione regolare, Maiuscole/minuscole e Inverti](shots/filter-lines.svg)

- *Espressione regolare* interpreta il testo come espressione regolare.
- *Maiuscole/minuscole* distingue le lettere maiuscole dalle minuscole.
- *Inverti (righe non corrispondenti)* mostra le righe che non lo contengono.

## L'albero dei dati

`Shift+F3` su un file JSON, YAML, TOML, XML o elenco di proprietà ne mostra i dati come albero, e `Shift+F3` di
nuovo torna al testo. La riga in basso è il percorso del nodo sotto il cursore.

![L'albero dei dati di un file JSON: le sue chiavi e i suoi valori, i rami panels e servers aperti, e in basso .panels, il percorso del nodo sotto il cursore](shots/data-tree.svg)

| Tasto | Cosa fa |
|---|---|
| `F7` | Cerca nelle chiavi e nei valori; `Shift+F7` cerca di nuovo |
| `Ctrl+S` | Trova una chiave mentre la digiti |
| `Ctrl+Ins` | Copia il percorso del nodo negli appunti |
| `Ctrl+Shift+C` | Copia il valore del nodo negli appunti |
| `Shift+F4` | Modifica il file |
| `Esc` | Chiude la finestra |

Il menu *Dati* ha gli stessi comandi, e in più *Espandi tutto*.

## Ricerca in una tabella

`F7` nella tabella cerca un testo nei record. `Shift+F7` ripete la ricerca.

- *Testo da cercare* è il testo da cercare.
- *Maiuscole/minuscole* distingue le lettere maiuscole dalle minuscole.
- *Ambito*: *Nel campo corrente* cerca solo nella colonna in cui si trova il cursore, *Tutti i campi* in ogni
  colonna.
- *Direzione*: *Avanti* dal cursore verso l'ultimo record, *Indietro* verso il primo, o *Dall'inizio* a partire
  dal primo record.

## Tabelle

Un file dBase, SQLite o CSV si apre come tabella di record.

![Un file CSV come tabella: una riga d'intestazione di cinque colonne e otto record, e 1/8 sulla cornice inferiore](shots/table-view.svg)

- `F2` mostra la struttura della tabella: i suoi campi e i loro tipi.
- `F3` su un campo memo mostra il testo del memo in un riquadro, dove funzionano i tasti del visore.
- `F6` su un file SQLite chiede una query. Viene eseguita solo una query che legge; il file non viene mai
  modificato.
- `Shift+F6` su un file CSV o TSV stabilisce come viene diviso in celle: il *Separatore* (*Virgola*, *Punto e
  virgola*, *Tab*, *Barra verticale*, o *Altro* con il carattere digitato accanto), se la *Prima riga
  d'intestazione* lo è, e la *Codifica*.
