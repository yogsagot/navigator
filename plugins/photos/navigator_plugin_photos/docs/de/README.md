# Fotos

Das Plugin photos zeigt in den Panels, was das EXIF eines Bildes sagt, benennt Bilder danach um, wann sie aufgenommen wurden, und wandelt viele Bilder auf einmal um. Es braucht Pillow, die Bildbibliothek für Python (`pip install Pillow`); ohne sie sind die Befehle grau und sagen das.

## In den Panels

Das Fenster *Spalten einrichten* (`Alt+K`) bietet für die ausführliche Ansicht drei Spalten, anfangs ausgeschaltet:

| Spalte | Was sie zeigt |
|---|---|
| *Aufgenommen* | Wann das Bild aufgenommen wurde, wie die Kamera es aufgezeichnet hat |
| *Kamera* | Hersteller und Modell der Kamera |
| *Pixel* | Breite und Höhe des Bildes, so wie es zu sehen ist (ein Bild, das die Kamera als gedreht aufgezeichnet hat, wird gedreht gezeigt) |

`Alt+B` (Sortierreihenfolge) bietet *nach Aufnahmedatum*: die Bilder vom ältesten an, danach die Dateien, die nicht sagen, wann sie aufgenommen wurden.

Die Bilder werden nur gelesen, solange eine dieser Spalten angezeigt wird oder das Panel nach Aufnahmedatum sortiert ist; in einem Verzeichnis, in dem Sie sie nicht nutzen, kostet das Plugin also nichts. Gelesen werden Bilder in JPEG, TIFF, PNG, WebP und (mit den Pillow-Plugins dafür) HEIC und AVIF.

## Nach Aufnahmedatum umbenennen

Markieren Sie die Bilder und wählen Sie `Extras > Plugins > Fotos (EXIF) > Nach Aufnahmedatum umbenennen...` oder denselben Eintrag im Kontextmenü eines Bildes (unter *Plugins*). Das öffnet das Fenster zum mehrfachen Umbenennen (`Alt+A`) mit dem Aufnahmedatum jedes Bildes als seiner Zeit und der Namensmaske `[Y]-[M]-[D]_[h][m][s]`, sodass aus `IMG_4021.jpg` `2026-07-14_183302.jpg` wird. Alles, was das Fenster kann, steht zur Verfügung: Ändern Sie die Maske (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), sehen Sie jeden neuen Namen, bevor etwas umbenannt wird, und machen Sie das Umbenennen mit `Ctrl+Z` rückgängig. Ein Bild, das nicht sagt, wann es aufgenommen wurde, nimmt die Zeit seiner Datei.

Die Maske, mit der Sie hier begonnen haben, wird nicht als die eigene des Fensters behalten: Das nächste `Alt+A` beginnt mit dem, was Sie dort zuletzt verwendet haben.

## Bilder umwandeln

Markieren Sie die Bilder und wählen Sie `Extras > Plugins > Fotos (EXIF) > Bilder umwandeln...`:

| Auswahl | Was sie bewirkt |
|---|---|
| *Aufrichten* | Dreht jedes Bild so, wie die Kamera aufgezeichnet hat, dass sie gehalten wurde, damit es überall richtig herum erscheint |
| *Verkleinern* | Verkleinert ein Bild, dessen längste Seite mehr als die angegebene Zahl an Pixeln misst; ein kleineres bleibt, wie es ist |
| *Metadaten entfernen* | Lässt das EXIF (Kamera, Einstellungen, den Aufnahmeort) und das Farbprofil weg. Tun Sie das, bevor Sie Bilder weitergeben |
| *Dateizeiten behalten* | Die neuen Dateien behalten die Änderungszeiten der Originale |
| *Dateiformat* | Speichert als JPEG, PNG, WebP oder TIFF oder jedes in seinem eigenen Format |
| *Qualität* | Für JPEG und WebP: 95 ist vom Original kaum zu unterscheiden, niedriger ist kleiner |
| *Schreiben* | Über die Originale oder als neue Dateien, deren Namen das Suffix angehängt bekommen (`photo_edited.jpg`) |

Ein JPEG verliert bei jedem erneuten Speichern ein wenig Qualität, was auch immer gewählt ist. Das Umwandeln in ein anderes Format schreibt eine neue Datei (`photo.png`) und lässt das Original bestehen. Jedes Bild wird ganz oder gar nicht geschrieben: Eines, das fehlschlägt, wird am Ende aufgeführt, und die anderen werden erledigt.
