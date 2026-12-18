# PDF-Hilfsmittel

Die PDF-Hilfsmittel arbeiten mit den im Panel ausgewählten PDF-Dateien: den markierten oder der unter dem Cursor. Sie liegen unter `Extras > Plugins > PDF-Hilfsmittel`; *Seiten drehen* und *Seiten extrahieren* stehen auch im Kontextmenü einer PDF-Datei (unter *Plugins*).

Jede neue Datei entsteht neben dem Original, im selben Verzeichnis, und eine vorhandene Datei wird nie überschrieben: Ein bereits vergebener Name bekommt eine Nummer, wie in `merged (2).pdf`. Die einzige Ausnahme ist *Seiten drehen* mit *Original ersetzen*. Eine Datei wird ganz oder gar nicht geschrieben, und ein langer Vorgang zeigt seinen Fortschritt und lässt sich abbrechen.

## Zusammenführen

`Zusammenführen...` setzt die Seiten der ausgewählten PDF-Dateien (zwei oder mehr) nacheinander in eine neue Datei. Der Dialog listet sie in der Reihenfolge, in der ihre Seiten folgen werden: Verschieben Sie eine mit *Nach oben* und *Nach unten*, und geben Sie der neuen Datei einen Namen (anfangs `merged.pdf`).

## In Seiten aufteilen

Jede Seite jeder ausgewählten PDF-Datei wird zu einer eigenen Datei: Aus `report.pdf` werden `report-001.pdf`, `report-002.pdf` und so weiter.

## Seiten extrahieren

Fragt, welche Seiten, und schreibt sie dann in der angegebenen Reihenfolge in eine neue Datei, die nach ihnen benannt ist: `report-p1-3,5.pdf`. Seiten werden wie in einem Druckdialog angegeben: `1-3, 5, 8-` sind die Seiten 1 bis 3, Seite 5 und Seite 8 bis zum Ende; `3,1` stellt Seite 3 vor Seite 1.

## Seiten drehen

Fragt, welche Seiten (anfangs alle) und in welche Richtung: 90 Grad im Uhrzeigersinn, 180 Grad oder 90 Grad gegen den Uhrzeigersinn. Das Ergebnis kommt in `report-rotated.pdf` oder, mit *Original ersetzen*, über die Datei selbst.

## Verschlüsseln und entschlüsseln

`Verschlüsseln...` fragt zweimal nach einem Passwort und schreibt `report-encrypted.pdf`, das beim Öffnen nach diesem Passwort fragt. Es verwendet AES-256, wenn das Python-Paket `cryptography` installiert ist; ohne es wird das schwächere RC4 verwendet, und Sie erhalten einen Hinweis darauf.

`Entschlüsseln...` fragt nach dem Passwort der ausgewählten verschlüsselten PDF-Dateien und schreibt `report-decrypted.pdf` ohne Passwort.

Eine PDF-Datei, die ein Passwort verlangt, lässt sich nicht zusammenführen, aufteilen, drehen, und es lassen sich keine Seiten aus ihr extrahieren: Entschlüsseln Sie sie zuerst.
