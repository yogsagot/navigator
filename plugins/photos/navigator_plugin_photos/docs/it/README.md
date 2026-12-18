# Foto

Il plugin photos mostra nei pannelli ciò che dice l'EXIF di un'immagine, rinomina le immagini in base a quando sono
state scattate e trasforma molte immagini in una volta. Richiede Pillow, la libreria Python per le immagini
(`pip install Pillow`); senza di essa i comandi sono disattivati in grigio e lo segnalano.

## Nei pannelli

Il riquadro *Impostazione colonne* (`Alt+K`) offre tre colonne per la vista dettagliata, disattivate all'inizio:

| Colonna | Che cosa mostra |
|---|---|
| *Scattata* | Quando è stata scattata l'immagine, come l'ha registrato la fotocamera |
| *Fotocamera* | Marca e modello della fotocamera |
| *Pixel* | Larghezza e altezza, come l'immagine si vede (un'immagine che la fotocamera ha registrato come ruotata è mostrata ruotata) |

`Alt+B` (ordinamento) offre *per data di scatto*: le immagini dalla più vecchia, poi i file che non indicano quando
sono stati scattati.

Le immagini vengono lette solo mentre è mostrata una di queste colonne, o il pannello è ordinato per data di scatto,
quindi il plugin non costa nulla in una directory in cui non le si usa. Vengono lette le immagini JPEG, TIFF, PNG,
WebP e (con i relativi plugin di Pillow) HEIC e AVIF.

## Rinomina per data di scatto

Selezionare le immagini e scegliere `Utilità > Plugin > Foto (EXIF) > Rinomina per data di scatto...`, o la stessa
voce nel menu del tasto destro di un'immagine (sotto *Plugin*). Si apre il riquadro di rinomina multipla (`Alt+A`)
con la data di scatto di ogni immagine come sua ora e la maschera del nome `[Y]-[M]-[D]_[h][m][s]`, così
`IMG_4021.jpg` diventa `2026-07-14_183302.jpg`. Tutto ciò che fa il riquadro è disponibile: modificare la maschera
(`[Y][M][D]_[C:3]`, `[N]_[Y]`...), vedere ogni nuovo nome prima che qualcosa venga rinominato e annullare la rinomina
con `Ctrl+Z`. Un'immagine che non indica quando è stata scattata usa l'ora del proprio file.

La maschera con cui si è iniziato qui non viene conservata come quella del riquadro: il successivo `Alt+A` riparte da
quella usata lì l'ultima volta.

## Trasforma immagini

Selezionare le immagini e scegliere `Utilità > Plugin > Foto (EXIF) > Trasforma immagini...`:

| Scelta | Che cosa fa |
|---|---|
| *Raddrizza* | Ruota ogni immagine nel modo in cui la fotocamera ha registrato che era tenuta, così appare dritta ovunque |
| *Riduci* | Rimpicciolisce un'immagine il cui lato più lungo supera il numero di pixel indicato; una più piccola resta com'è |
| *Togli i metadati* | Omette l'EXIF (fotocamera, impostazioni, il luogo dello scatto) e il profilo colore. Farlo prima di condividere immagini |
| *Conserva le date dei file* | I nuovi file mantengono le date di modifica degli originali |
| *Formato file* | Salva come JPEG, PNG, WebP o TIFF, oppure ciascuna nel proprio formato |
| *Qualità* | Per JPEG e WebP: 95 si distingue appena dall'originale, un valore più basso dà un file più piccolo |
| *Scrivi* | Sopra gli originali, o come nuovi file al cui nome è aggiunto il suffisso (`photo_edited.jpg`) |

Salvare di nuovo un JPEG perde un po' di qualità ogni volta, qualunque cosa si scelga. La conversione in un altro
formato scrive un nuovo file (`photo.png`) e lascia l'originale. Ogni immagine viene scritta per intero o per niente:
quella che non riesce viene elencata alla fine, e le altre vengono completate.
