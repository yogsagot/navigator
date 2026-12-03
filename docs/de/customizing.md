# Tasten und Farben

## Tastenbelegung

*Optionen > Konfiguration > Tastenbelegung* ändert, welche Taste was tut. Die Tasten sind in Abschnitten
aufgeführt, einer für jeden Ort, an dem sie wirken: überall, der Dateimanager, der Editor, der Betrachter, Dialoge
und so weiter.

![Der Dialog Tastenbelegung: links die Abschnitte, die Befehle eines davon mit ihren Tasten, rechts die Schaltflächen](shots/key-bindings.svg)

Wählen Sie einen Befehl und drücken Sie die Taste, die Sie dafür wollen.

*Speichern* schreibt die ganze Belegung in eine Datei, und *Laden* liest eine. Navigator bringt vier Belegungen
mit: seine Standardbelegung und Belegungen nach WordStar, DOS Navigator 1.51 und Emacs.

Die Belegungen werden in `keybindings.ini` im Konfigurationsverzeichnis gespeichert. Tasten, die den Cursor in
Listen und im Text bewegen, sind fest.

## Farben

*Optionen > Farben* ändert die Farben des verwendeten Themas.

![Der Dialog Farben: die Gruppe Dateipanel gewählt, ihre Elemente, die Vorder- und Hintergrundfarbe, die Attribute und ein Textbeispiel](shots/colors.svg)

- *Gruppe* und *Element* wählen, was eingefärbt wird.
- *Vordergrund* und *Hintergrund* wählen aus den sechzehn Farben; die Zeilen daneben nehmen jede Farbe an, als
  Name oder als `#rrggbb`.
- Die fünf Kästchen setzen fett, gedimmt, kursiv, unterstrichen und invertiert. Ein Kästchen mit `?` lässt das
  Attribut so, wie das Element es erbt.

Der Bildschirm folgt Ihren Änderungen sofort. *OK* behält die Änderungen für dieses Thema; *Abbrechen* stellt
alles zurück.

*Palette speichern* speichert die Farben als eigenes Thema, das `--theme` und *Palette laden* dann finden.
*Palette laden* übernimmt die Farben eines anderen Themas.

Um ein anderes Thema zu verwenden, starten Sie Navigator mit `--theme NAME`; `--list-themes` nennt sie.
