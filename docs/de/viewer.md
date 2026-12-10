# Der Betrachter

`F3` zeigt die Datei unter dem Cursor an, ohne sie zu verändern. Er öffnet sich sofort, ganz gleich, wie groß die
Datei ist.

![Der Betrachter mit einer Python-Datei, ihr Text eingefärbt, mit der Position in der Datei auf dem unteren Rahmen](shots/viewer.svg)

## Tasten

| Taste | Wirkung |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Blättern |
| `F2` | Lange Zeilen umbrechen oder den Umbruch beenden |
| `F4` | Zwischen Text, Hex und Dump wechseln |
| `F5` | Zu einer Adresse springen |
| `F6` | Den Zeichenfilter wechseln |
| `F7` | Suchen; `Shift+F7` sucht erneut, `Ctrl+F7` rückwärts |
| `Shift+F3` | Eine Markdown-, HTML- oder ähnliche Datei aufbereitet oder als Quelltext zeigen |
| `Shift+F4` | Die Datei bearbeiten |
| `Shift+F5` | Die Datei unter einem anderen Namen speichern |
| `Shift+F6` | Die Kodierung wählen, in der der Text gelesen wird |
| `Ctrl+T` | Dem Ende einer wachsenden Datei folgen |
| `Ctrl+G` | Nur die Zeilen zeigen, die zu einem Text passen |
| `Alt+PgDn` | Die zuvor angesehenen Dateien auflisten |
| `Esc`, `F3` | Den Betrachter schließen |

![Dieselbe Datei im Hex-Modus: der Offset, die Bytes und die Zeichen, die sie darstellen](shots/viewer-hex.svg)

Dieselben Befehle stehen im Menü *Ansicht*, das in der Menüleiste erscheint, solange ein Betrachter offen ist.

Im Hex-Modus können Sie Bytes ändern: Tippen Sie Hex-Ziffern darüber, oder drücken Sie `Tab` und tippen Sie
Zeichen. `Shift+F2` schreibt die Änderungen in die Datei.

## Eine Datei öffnen

| Taste oder Eintrag | Wirkung |
|---|---|
| `F3`, *Datei > Ansicht > Wie sie ist* | Zeigt die Datei unter dem Cursor so, wie ihre Art am besten dargestellt wird (siehe unten) |
| `Alt+F3`, *Datei > Ansicht > Alternativ ansehen* | Zeigt sie im Betrachter von Navigator, nie als Tabelle, als Archiv oder mit dem Programm aus `viewers.ini` |
| *Datei > Ansicht > Als Text*, *Als Hex* | Öffnet den Betrachter im Text- oder im Hex-Modus |
| *Datei > Ansicht > Als Datenbank* | Öffnet eine dBase- oder SQLite-Datei als [Tabelle](#tabellen), unabhängig von ihrem Namen |
| *Datei > Ansicht > Als Tabellenkalkulation* | Öffnet eine CSV- oder TSV-Datei als Tabelle |
| *Datei > Ansicht > Öffnen...* | Zeigt eine Datei, die Sie in einem [Dateidialog](dialogs.md#eine-datei-wählen) wählen, ganz ohne Dateimanager |
| `Alt+PgDn` | Zeigt eine Datei aus der Liste der zuvor angesehenen Dateien |

`F3` öffnet eine dBase-, SQLite- oder CSV-Datei als Tabelle und betritt ein Archiv, wie es `Enter` tut. Andernfalls
zeigt das Programm, das `viewers.ini` für die Datei nennt, sie an ([Dateizuordnungen](user-menu.md#dateizuordnungen));
sonst tut es der Betrachter von Navigator. Ist *Interner Betrachter* auf der Seite [System](settings.md#system) der
Einstellungen nicht angekreuzt, führt `F3` das Programm aus `viewers.ini` aus, sonst `$PAGER`.

`F3` auf einem Verzeichnis berechnet die Größe von allem, was darin liegt.

## Was er besonders darstellt

Manche Dateien werden als etwas anderes als ihr Text gezeigt. `Shift+F3` oder *Ansicht > Aufbereitete Ansicht*
wechselt zwischen dieser Darstellung und dem eigenen Text der Datei; eine Markierung auf dem unteren Rahmen, etwa
`{Markdown}`, ist durchgestrichen, solange Sie den Text sehen, und ein Klick darauf wechselt ebenfalls.

![Eine Markdown-Datei als Seite: eine unterstrichene Überschrift, ein Absatz, eine Liste mit Aufzählungszeichen und eine Tabelle, und {Markdown} auf dem unteren Rahmen](shots/markup-view.svg)

- **Markdown und HTML** werden als Seite gezeigt: Überschriften, Listen, Tabellen, Zitate und
  Codeblöcke gesetzt und Absätze auf die Breite des Fensters umbrochen. Ihr Terminal kann einen Link auf der Seite
  öffnen. Die Suche mit `F7` durchsucht den Text der Datei selbst und zeigt die Stelle auf der Seite.
- Mit dem [Plugin](plugins.md) *documents* werden auch **reStructuredText-, EPUB-, Word- und OpenDocument-Dateien** als Seite
  gezeigt, und **ein PDF** als sein Text, Seite für Seite: Bilder darin werden ausgelassen, und `F7` findet den Text
  eines PDF nicht, da er in der Datei gepackt ist.
- **ANSI-Art** (`.ans`) wird in ihren eigenen Farben gemalt, wie ein DOS-Bildschirm oder eine Mailbox sie zeichnete:
  mit ihren Block- und Linienzeichen aus Codepage 437, ihren sechzehn VGA-Farben und ihren Cursorbewegungen.
  `Shift+F3` zeigt stattdessen ihre Escape-Codes.
- **Ein Bild** wird als Bild gezeichnet, auf einem Terminal, das eines zeichnen kann, über das Grafikprotokoll von
  kitty oder über Sixel. Die meisten Bildarten brauchen das Python-Paket Pillow (`pip install navigator-fm[images]`);
  ohne es wird nur ein PNG auf kitty gezeichnet. Anderswo werden die Bytes des Bildes gezeigt. `--graphics` auf der
  [Befehlszeile](command-line.md#farben-und-zeichen) sagt, was das Terminal kann, wenn das Nachfragen schiefgeht.
- **JSON, YAML, TOML, XML und Property-Listen** öffnen sich als Text, und `Shift+F3` zeigt sie als
  [Datenbaum](#der-datenbaum).
- **dBase-, SQLite- und CSV-Dateien** öffnen sich als [Tabelle](#tabellen) von Datensätzen in einem eigenen Fenster.

Eine Datei über 4 MB, oder ein Bild über 64 MB, wird als ihr Text gezeigt. Die Einstellungen
[Betrachtertypen](settings.md#betrachtertypen) legen fest, welche Arten besonders dargestellt werden und anhand welcher
Dateimasken.

## Schnellansicht

`Ctrl+Q` zeigt die Datei unter dem Cursor an der Stelle des anderen Panels und folgt dem Cursor, wenn er sich
bewegt. `Tab` bringt die Tastatur in die Ansicht, wo die Tasten des Betrachters wirken.

![Schnellansicht an der Stelle des rechten Panels: der Text der Datei LICENSE unter dem Cursor des linken Panels](shots/quick-view.svg)

## Suchen

`F7` durchsucht die Datei. `Shift+F7` sucht erneut und `Ctrl+F7` sucht rückwärts.

![Der Suchdialog des Betrachters: der Text, derselbe Text als Hex-Bytes, Optionen und die Richtung](shots/viewer-find.svg)

- *Suchen nach* ist der gesuchte Text. *Hex* ist dieselbe Suche, als Bytes in Hex-Ziffern geschrieben; tippen Sie
  in die Zeile, die zu dem passt, was Sie suchen.
- *Groß/Klein beachten* unterscheidet Groß- von Kleinbuchstaben.
- *Ganze Wörter* übergeht den Text dort, wo er Teil eines längeren Wortes ist.
- *Richtung*: *Vorwärts* zum Ende der Datei hin oder *Rückwärts* zu ihrem Anfang hin.

Die Suche in einer großen Datei zeigt ihren Fortschritt, und *Stopp*, `Esc` oder `Enter` beendet sie.

## Zu einer Adresse springen

`F5` im Hex-Modus fragt nach einer *Adresse*, einer in Hex geschriebenen Position in der Datei, und zeigt die Datei
ab dort.

## Zeilen filtern

`Ctrl+G` oder *Ansicht > Zeilen filtern* zeigt nur die Zeilen, die einen Text enthalten.

![Der Dialog Zeilen filtern: der Text error und die Optionen Regulärer Ausdruck, Groß/Klein beachten und Umkehren](shots/filter-lines.svg)

- *Regulärer Ausdruck* nimmt den Text als regulären Ausdruck.
- *Groß/Klein beachten* unterscheidet Groß- von Kleinbuchstaben.
- *Umkehren (nicht passende Zeilen)* zeigt die Zeilen, die ihn nicht enthalten.

## Der Datenbaum

`Shift+F3` auf einer JSON-, YAML-, TOML-, XML- oder Property-List-Datei zeigt ihre Daten als Baum, und `Shift+F3`
führt erneut zurück zum Text. Die Zeile unten ist der Pfad des Knotens unter dem Cursor.

![Der Datenbaum einer JSON-Datei: ihre Schlüssel und Werte, die Zweige panels und servers geöffnet, und unten .panels, der Pfad des Knotens unter dem Cursor](shots/data-tree.svg)

| Taste | Wirkung |
|---|---|
| `F7` | Die Schlüssel und Werte durchsuchen; `Shift+F7` sucht erneut |
| `Ctrl+S` | Einen Schlüssel beim Tippen finden |
| `Ctrl+Ins` | Den Pfad des Knotens in die Zwischenablage kopieren |
| `Ctrl+Shift+C` | Den Wert des Knotens in die Zwischenablage kopieren |
| `Shift+F4` | Die Datei bearbeiten |
| `Esc` | Das Fenster schließen |

Das Menü *Daten* enthält dieselben Befehle und dazu *Alles aufklappen*.

## Eine Tabelle durchsuchen

`F7` in der Tabelle durchsucht die Datensätze nach einem Text. `Shift+F7` wiederholt die Suche.

- *Suchtext* ist der gesuchte Text.
- *Groß/Klein beachten* unterscheidet Groß- von Kleinbuchstaben.
- *Bereich*: *Im Cursorfeld* sucht nur in der Spalte, in der der Cursor steht, *Alle Felder* in jeder Spalte.
- *Richtung*: *Vorwärts* vom Cursor zum letzten Datensatz hin, *Rückwärts* zum ersten hin, oder *Ab Beginn* vom
  ersten Datensatz an.

## Tabellen

Eine dBase-, SQLite- oder CSV-Datei öffnet sich als Tabelle von Datensätzen.

![Eine CSV-Datei als Tabelle: eine Kopfzeile mit fünf Spalten und acht Datensätze, und 1/8 auf dem unteren Rahmen](shots/table-view.svg)

- `F2` zeigt die Struktur der Tabelle: ihre Felder und deren Typen.
- `F3` auf einem Memofeld zeigt den Text des Memos in einem Dialog, in dem die Tasten des Betrachters wirken.
- `F6` auf einer SQLite-Datei fragt nach einer Abfrage. Nur eine lesende Abfrage wird ausgeführt; die Datei wird
  nie verändert.
- `Shift+F6` auf einer CSV- oder TSV-Datei legt fest, wie sie in Zellen zerlegt wird: das *Trennzeichen* (*Komma*,
  *Semikolon*, *Tab*, *Pipe* oder *Anderes* mit dem daneben eingegebenen Zeichen), ob *Erste Zeile ist Kopfzeile*
  gilt, und die *Kodierung*.
