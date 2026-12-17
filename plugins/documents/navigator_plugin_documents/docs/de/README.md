# Dokumente

Das Plugin documents lässt F3 Bücher, Office-Dokumente, Notebooks, reStructuredText und PDF lesen. Sie öffnen sich im
Betrachter in der Ansicht *Aufbereitete Ansicht*, gesetzt wie eine HTML-Seite: Überschriften, Absätze, Listen, Tabellen aus
Rahmenzeichen und Links, denen Sie folgen können. `Shift+F3` oder `Ansicht > Aufbereitete Ansicht` kehrt zu den eigenen
Bytes der Datei zurück.

| Dateien | Was gezeigt wird |
|---|---|
| `.epub` | Ein EPUB-Buch: sein Titel, dann jedes Kapitel in Lesereihenfolge |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Ein Word-Dokument: Überschriften, nummerierte Listen und Aufzählungen, Tabellen, Fett und Kursiv, Links, dann die Fuß- und Endnoten |
| `.odt`, `.ott` | Ein OpenDocument-Text: Überschriften, Listen, Tabellen, Links, dann die Anmerkungen |
| `.ods`, `.ots` | Eine OpenDocument-Tabellenkalkulation: jedes Blatt eine Überschrift und eine Tabelle dessen, was seine Zellen zeigen, höchstens 2000 Zeilen und 256 Spalten |
| `.odp`, `.otp` | Eine OpenDocument-Präsentation: jede Folie eine Überschrift und ihr Text |
| `.fb2`, `.fb2.zip` | Ein FictionBook-Buch: Titel, Autoren, Annotation, dann seine Kapitel, Gedichte und Epigraphe |
| `.ipynb` | Ein Jupyter-Notebook: seine Markdown-Zellen, jede Codezelle in der Sprache des Kernels eingefärbt, und was die Zelle ausgegeben hat |
| `.rst`, `.rest` | Eine reStructuredText-Seite: Abschnitte, Listen, Tabellen, Literalblöcke und Links, gelesen von docutils |
| `.pdf` | Der Text einer PDF, Seite für Seite, gelesen von pypdf. Bilder bleiben weg, und `F7` findet den Text einer PDF nicht, weil er in der Datei gepackt ist |

Was ein Textverarbeitungsprogramm gestaltet – Schriften, Seitenumbrüche, Bilder, Spalten – wird nicht gezeigt; ein
Bild erscheint als seine Beschreibung in Klammern, sofern es eine hat. Eine Datei bis 64 MiB öffnet sich; gelesen wird
nur ihr Text.

Eine Datei, die nicht ist, was ihr Name sagt, oder die beschädigt ist, öffnet sich als Seite, die den Grund nennt.
Ebenso ein Dokument, das verschlüsselt ist, oder eines, dessen Teile zu weit mehr entpacken würden, als die Datei
enthält.

## Einstellungen

*Optionen > Einstellungen > Dokumente* legt fest, ob F3 reStructuredText und PDF aufbereitet und welche Dateinamen
jedes Format übernimmt, als durch `;` getrennte Masken. Ein abgeschaltetes Format öffnet sich als der eigene Text der
Datei. Die Änderungen gelten ab der nächsten Datei, die F3 öffnet.
