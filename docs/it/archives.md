# Archivi

Navigator mostra un archivio come una directory: `Enter` su un file zip o tar vi entra, e i file che contiene si
possono visualizzare e copiare fuori come tutti gli altri. Questa pagina tratta l'apertura, la creazione e
l'estrazione degli archivi.

## Aprire un archivio

![Un file zip aperto in un pannello nella vista dettagliata: le sue directory e i suoi file con dimensione, dimensione compressa, rapporto e data, e la dimensione compressa e il rapporto del file sotto il cursore](shots/open-archive.svg)

`Enter` o `Ctrl+PgDn` su un archivio vi entra; `..` al suo livello più alto ne esce. `Enter` riconosce un archivio
dal nome: `.zip`, `.tar.gz`, `.7z`, `.deb` e simili. *File > Archivio > Apri archivio*, o `Ctrl+PgDn`, apre il
file sotto il cursore come archivio qualunque sia il suo nome, ed è il modo per guardare dentro una libreria
statica (`.a`) o un AppImage, che `Enter` eseguirebbe. Con *ENTER apre gli archivi* non spuntato nella pagina
[Pannelli file](settings.md#pannelli-file) delle impostazioni, lo fa solo `Ctrl+PgDn`.

All'interno, `F5` copia i file fuori. Dove il formato può essere modificato, `F8` elimina i file e si possono anche
copiare file dentro. La vista dettagliata mostra la dimensione compressa di ogni file e quanto è stato compresso.

| Formato | Che cosa richiede | Modificabile |
|---|---|---|
| ZIP, TAR, e TAR compresso con gzip, bzip2 o xz | Nulla | Sì |
| Un singolo file compresso con gzip, bzip2, xz o lzma | Nulla | Solo quell'unico file |
| TAR o un singolo file compresso con zstd | Il programma `zstd`, prima di Python 3.14 | Sì; un singolo file, solo quel file |
| 7Z | 7-Zip (`7z`, `7zz` o `7za`) | Sì |
| RAR | `unrar`, o `7z` o `7zz` di 7-Zip | Solo con `rar` di RARLAB |
| Pacchetti Debian e RPM, CPIO, librerie statiche (`.a`) | Nulla | No |
| Immagini SquashFS e AppImage | `unsquashfs`, da squashfs-tools | No |

Quando manca un programma, `Enter` dice quale installare invece di eseguire il file. Un archivio con password la
chiede.

## Verificare un archivio

*File > Archivio > Verifica archivio*, all'interno di un archivio, legge per intero i file selezionati e controlla
ciascuno, oppure l'intero archivio quando il cursore è su `..` e nulla è marcato. Un file che non supera il
controllo viene nominato. *Solo verifica* nel riquadro [Estrai](#estrarre-file) fa lo stesso dall'esterno.

## Creare un archivio

`Shift+F1`, o *File > Archivio > Crea archivio*, comprime la selezione in un nuovo archivio.

![Il riquadro Crea archivio: il nome dell'archivio, il suo tipo, la compressione e tre opzioni](shots/create-archive.svg)

- *Archivia in* è il nome dell'archivio. La riga si apre sulla directory dell'altro pannello; un nome senza
  directory crea l'archivio in quella corrente. *Albero* sceglie la directory da un albero. Se l'archivio esiste
  già, ti viene chiesto se aggiungervi o sostituirlo.
- *Tipo di archivio* sceglie il formato. La terminazione del nome segue il tipo, e scrivere una terminazione
  sceglie il tipo. Un tipo che richiede un programma non installato è disattivato, e la riga sopra i pulsanti dice
  quale.
- *Compressione* scambia tempo per dimensione, da *Nessuna* a *Ultra*. I livelli che un formato non ha sono
  disattivati; un TAR semplice non ne ha nessuno.
- *Password* cifra l'archivio. È disponibile per ZIP e 7Z quando 7-Zip è installato, e per RAR. Ti viene chiesto
  di digitarla una seconda volta.

Opzioni:

- *Salva i percorsi* mantiene nell'archivio le directory di ogni file, non solo il suo nome.
- *Sposta i file* elimina i file una volta che sono nell'archivio.
- *Segui collegamenti* comprime ciò a cui punta un collegamento, non il collegamento stesso.

## Estrarre file

![Il riquadro Estrai file: dove estrarre, Estrai con i percorsi spuntato, Solo verifica, e i pulsanti OK, Annulla, Albero e Guida](shots/extract.svg)

`Shift+F2` su un archivio, o *File > Archivio > Estrai archivio*, lo estrae nella directory che indichi.
All'interno di un archivio, *Estrai in* estrae la selezione.

- *Estrai con i percorsi* crea le directory dell'archivio. Senza di esso ogni file va direttamente nella directory
  di destinazione.
- *Solo verifica* controlla l'archivio in cerca di errori e non scrive nulla.

*Albero* sceglie la directory di destinazione da un albero.
