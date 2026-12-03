# Panels

Der Dateimanager zeigt zwei Panels nebeneinander, die jeweils die Dateien eines Verzeichnisses auflisten. Eines
davon ist aktiv: Es hat den Leuchtbalken, Befehle wirken auf seine Dateien und bieten meist das Verzeichnis des
anderen Panels als Ziel für ein Ergebnis an.

![Ein Panel: zuerst die Verzeichnisse, dann die Dateien mit ihren Größen, und drei Zeilen über die Datei unter dem Cursor](shots/panel.svg)

## Bewegen

| Taste | Wirkung |
|---|---|
| `Tab` | Zum anderen Panel wechseln |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Den Cursor bewegen |
| `Enter` | In ein Verzeichnis oder Archiv gehen, ein Programm ausführen oder eine Datei öffnen |
| `Backspace`, `Ctrl+PgUp` | Zum übergeordneten Verzeichnis gehen |
| `Ctrl+\` | Zum Wurzelverzeichnis gehen |
| `Ctrl+R` | Das Verzeichnis neu einlesen |
| `Alt+Backspace` | Die Verzeichnisse auflisten, in denen Sie waren |
| `Alt+=` | Dasselbe Verzeichnis im anderen Panel zeigen |
| `Ctrl+U` | Die beiden Panels vertauschen |

Getippte Buchstaben landen auf der Befehlszeile unter den Panels; siehe [die Befehlszeile](console.md).

Ein Panel liest sein Verzeichnis von selbst neu ein, wenn sich darin etwas ändert.

## Ansichten

`Ctrl+Y` schaltet durch drei Ansichten eines Panels:

![Ein Panel in der ausführlichen Ansicht: Name, Größe, Attribute und Datum jeder Datei in Spalten](shots/panel-detailed.svg)

- *Einfach*: Namen und Größen.
- *Ausführlich*: Namen mit Größe, Attributen, Eigentümer und Datum in Spalten. `Alt+K` wählt die Spalten.
- *Liste*: nur Namen, in mehreren Spalten.

In der einfachen und der ausführlichen Ansicht rollen `Left` und `Right` lange Namen. In der ausführlichen Ansicht
sortiert ein Klick auf den Titel einer Spalte nach dieser Spalte, und ein zweiter Klick kehrt die Reihenfolge um.

`Ctrl+H` zeigt oder verbirgt versteckte Dateien, und `Alt+I` zeigt oder verbirgt die Zeilen unter der Liste.

## Sortieren

`Alt+B` wählt die Reihenfolge eines Panels: nach Name, Erweiterung, Größe, Zeit, Attributen, Eigentümer oder Typ,
jeweils in beide Richtungen, oder unsortiert. Verzeichnisse werden vor Dateien aufgelistet.

## Dateien markieren

Befehle wirken auf die markierten Dateien oder, wenn keine markiert ist, auf die Datei unter dem Cursor.

| Taste | Wirkung |
|---|---|
| `Ins` oder `Space` bei leerer Befehlszeile | Die Datei markieren oder die Markierung aufheben und nach unten gehen |
| `Gray +` | Die Dateien markieren, die zu einer Maske passen |
| `Gray -` | Die Markierung der Dateien aufheben, die zu einer Maske passen |
| `Gray *` | Die Markierungen umkehren |
| `Ctrl+A` | Alles markieren |

Mit der Maus markiert die mittlere Taste eine Datei, und Ziehen mit ihr markiert jede überstrichene Datei. `Shift`
oder `Ctrl` mit einem Linksklick markiert vom Cursor bis zur angeklickten Datei.

Die Zeilen unter der Liste sagen, wie viele Dateien markiert sind und wie groß sie zusammen sind.

## Schnellsuche

`Ctrl+S` startet eine Suche nach Namen: Tippen Sie die ersten Buchstaben, und der Cursor geht zum ersten Namen,
der damit beginnt. `Ctrl+S` erneut geht zum nächsten. `Esc` beendet die Suche; jede andere Taste beendet sie und
tut, was sie sonst tut, sodass `Enter` direkt in das gefundene Verzeichnis geht.

## Über die Zwischenablage kopieren

`Ctrl+C` kopiert die Auswahl und `Ctrl+X` schneidet sie aus; `Ctrl+V` in einem anderen Verzeichnis fügt die
Dateien dort ein und fragt dabei wie [Kopieren und Verschieben](file-operations.md#kopieren-und-verschieben). `Esc` vergisst
die Dateien. Diese Tasten wirken auf das Panel, solange die Befehlszeile leer ist.

## Die andere Seite

Die Seite, die nicht aktiv ist, kann an der Stelle des Panels etwas anderes zeigen:

| Taste | Was sie zeigt |
|---|---|
| `Ctrl+T` | Einen Verzeichnisbaum |
| `Ctrl+Q` | Eine Schnellansicht der Datei unter dem Cursor |
| `Ctrl+L` | [Informationen](#das-infopanel) über das Verzeichnis, die Festplatte und die Datei unter dem Cursor |

Dieselbe Taste bringt das Panel zurück. `Ctrl+F1` und `Ctrl+F2` blenden die linke und die rechte Seite aus,
`Ctrl+P` blendet die nicht aktive Seite aus, und `Alt+Left` und `Alt+Right` verschieben die Trennlinie zwischen
den Seiten.

`Alt+F12` wechselt zu Miller-Spalten: einer Reihe schmaler Spalten, eine für jedes Verzeichnis auf dem Weg, mit
einer Vorschau dessen, was unter dem Cursor ist.

![Miller-Spalten: das Verzeichnis src, darin das Verzeichnis navkit mit widget.py unter dem Cursor, und der Anfang des Textes von widget.py](shots/miller.svg)

## Das Infopanel

`Ctrl+L` setzt Informationen über das aktive Panel an die Stelle des anderen Panels, und `Ctrl+L` erneut bringt
das Panel zurück. Es folgt dem aktiven Panel, während Sie sich bewegen:

![Das Infopanel: das Verzeichnis und seine Summen, die Datei unter dem Cursor mit Typ, Größe, Zeiten, Attributen, Eigentümer und Links, Größe, freier Platz und Bezeichnung der Festplatte sowie der Speicher](shots/info-panel.svg)

- der Name des Verzeichnisses und wie viele Dateien es enthält und ihre Größe;
- die Datei unter dem Cursor: ihr Typ, ihre Größe, Zeiten, Attribute, Eigentümer, Anzahl der Links und Inode. Ein
  Bild, ein Ton, ein Video, ein PDF und ein Programm erhalten mehr: ihre Größe in Pixeln, Länge, Datenströme,
  Seiten oder die Bibliotheken, die ein Programm braucht. Was ein Ton oder ein Video erhält, braucht `ffprobe` von
  FFmpeg;
- das Dateisystem, auf dem das Verzeichnis liegt: seine Größe, der freie Platz und sein Gerät oder seine
  Bezeichnung. Auf einem Server der Server und wie die Verbindung hergestellt wird; in einem Archiv das Archiv;
- der Arbeitsspeicher des Rechners, was Programme noch nutzen können und was Navigator selbst belegt;
- die Informationsdatei des Verzeichnisses, `DirInfo` oder `File_ID.DIZ`, falls es eine gibt.

Gibt es mehr, als hineinpasst, bringt `Tab` die Tastatur hinein, um es mit den Pfeilen, `PgUp` und `PgDn` zu
rollen; auch das Mausrad rollt es. Die Seite [Infopanel](settings.md#infopanel) der Einstellungen wählt, welche
Zeilen angezeigt werden.

## Mehr als ein Dateimanager

`Ctrl+F3` öffnet ein weiteres Dateimanager-Fenster. Siehe [Fenster](windows.md) zum Wechseln zwischen Fenstern.

## Dateimasken

Mehrere Dialoge nehmen eine Dateimaske an. Eine Maske ist ein oder mehrere durch `;` getrennte Muster, wobei `*`
für beliebigen Text und `?` für ein beliebiges einzelnes Zeichen steht. Ein Muster, das mit `-` beginnt, schließt
aus, was es trifft, und das letzte Muster, das zu einem Namen passt, entscheidet: `*;-*.bak` ist jede Datei außer
Sicherungskopien.

## Paneloptionen

`Alt+S` oder *Panel > Paneloptionen* legt fest, wie das aktive Panel seine Dateien auflistet. Dieselben
Einstellungen für jedes neue Panel stehen auf der Seite *Panel-Vorgaben* der
[Einstellungen](settings.md#panel-vorgaben).

- *Sortierung* wählt die Reihenfolge: nach Name, Erweiterung, Größe, Zeit, Attributen, Eigentümer oder Typ, oder
  unsortiert. *Umgekehrt* dreht sie um.
- *Verz.-Größe* ermittelt die Größe jedes Verzeichnisses und zeigt sie an.
- *Aktuelle Datei*, *Markierte Dateien*, *Summen* und *Freier Platz* wählen die Zeilen unter der Liste.
- *Dateien hervorheben* färbt Dateien nach ihrem Typ.
- *Ausführbare vorn* und *Archive vorn* listen diese Dateien vor den anderen auf.
- *Dateimaske* beschränkt das Panel auf die Dateien, die zu einer [Maske](#dateimasken) passen.

## Filter

`Alt+Del` oder *Panel > Markierung > Erweiterter Filter* wählt anhand ihrer Erweiterungen, welche Dateien das
Panel zeigt. Der Dialog listet `*` und eine Maske für jede im Verzeichnis gefundene Erweiterung auf.

![Der Dialog Filter: eine Maske für jede Erweiterung im Verzeichnis, zwei davon markiert](shots/filter.svg)

- `Space` oder `Ins` markiert eine Maske und geht zur nächsten. `+` markiert alle, `-` keine, und `*` kehrt die
  Markierungen um.
- *Zeigen* lässt das Panel die markierten Masken zeigen oder, wenn keine markiert ist, die unter dem Cursor.
- *Verbergen* lässt das Panel sie weg.
- *Schließen* schließt den Dialog. Nach *Zeigen* und *Verbergen* bleibt er offen, sodass Sie weiter wählen können.

Die Wahl von `*` zeigt wieder alles.

## Datei suchen

`Alt+F7` oder *Datei > Suchen* sucht Dateien nach Namen und nach ihrem Inhalt.

![Der Dialog Datei suchen: eine Dateimaske, der Suchtext, Optionen und der Bereich](shots/find-file.svg)

- *Dateimaske* gibt an, nach welchen Namen gesucht wird. Ein einfaches Wort ohne `*` und ohne Punkt findet jeden
  Namen, der damit beginnt.
- *Suchtext* beschränkt die Suche auf Dateien, die den Text enthalten. Lassen Sie ihn leer, um nur nach Namen zu
  suchen.

### Optionen

- *Erweiterte Suche* wendet auch die mit der Schaltfläche *Erweitert* gesetzten Grenzen an.
- *Groß/Klein beachten* unterscheidet im Text Groß- und Kleinbuchstaben.
- *Rekursive Suche* sucht auch in den Unterverzeichnissen.
- *Ganze Wörter* überspringt Text, der Teil eines längeren Wortes ist.
- *Regulärer Ausdruck* liest den Text als regulären Ausdruck, der über Zeilen hinweg passt.

### Bereich

- *Gesamtes Laufwerk* durchsucht die ganze Festplatte, auf der das Panel ist.
- *Aktuelles Verzeichnis* durchsucht das Verzeichnis des Panels.
- *Alle Laufwerke* durchsucht jede Festplatte.

### Die Ergebnisse

Die gefundenen Dateien werden im Panel aufgelistet, betitelt mit *Suche:* und der Maske. Sie können sie dort wie
alle anderen Dateien ansehen, bearbeiten, kopieren und löschen; die Zeile unter dem Panel sagt, in welchem
Verzeichnis jede liegt. `Enter` auf `..` geht zurück in das Verzeichnis, von dem aus Sie gesucht haben.

### Erweiterte Suche

Die Schaltfläche *Erweitert* setzt Grenzen, die gelten, solange *Erweiterte Suche* angekreuzt ist:

- *Datum nach* und *Datum vor* beschränken die Dateien danach, wann sie geändert wurden. Daten werden als
  Jahr-Monat-Tag geschrieben, etwa `2026-01-31`.
- *Größe über* und *Größe unter* beschränken sie nach Größe.
- *Art* beschränkt sie auf ausführbare Dateien, symbolische Verknüpfungen, versteckte Dateien, schreibgeschützte
  Dateien oder defekte Verknüpfungen.

*Alle leeren* entfernt jede Grenze.

### In Dateien ersetzen

`Alt+Shift+F7` öffnet denselben Dialog mit einer zusätzlichen Zeile, *Ersetzen durch*. Er findet die Dateien auf
dieselbe Weise und ersetzt den Text in jeder von ihnen.

## Eine Listendatei erstellen

`Alt+L` oder *Panel > Liste erstellen* schreibt die Namen der markierten Dateien in eine Textdatei.

![Der Dialog Dateiliste erstellen: der Name der Liste, eine Aktion für jede Datei und zwei Optionen](shots/make-list.svg)

- *Dateiname* ist die zu schreibende Datei. Ist sie bereits vorhanden, werden Sie gefragt, ob sie ersetzt oder an
  ihr Ende angefügt werden soll.
- *Aktion* macht die Liste, wenn ausgefüllt, zu einem Skript: eine Zeile pro Datei, mit dem Namen der Datei in den
  von Ihnen angegebenen Text eingesetzt. Mehrere Zeilen pro Datei werden durch `;` getrennt.
- *Pfade in Listendatei speichern* schreibt den ganzen Pfad jeder Datei, nicht nur ihren Namen.
- *Pfadbedarf automatisch bestimmen* schreibt einen Pfad nur für eine Datei, die nicht im eigenen Verzeichnis der
  Listendatei liegt.

In einer Aktion stehen diese Zeichen für Teile des Namens jeder Datei:

| Sie schreiben | Es wird zu |
|---|---|
| `!` | Der Name ohne seine Erweiterung |
| `.!` | Die Erweiterung, mit ihrem Punkt |
| `!\` | Das Verzeichnis der Datei, endend auf `/` |
| `!/` | Das Verzeichnis der Datei, ohne das abschließende `/` |
| `!!` | Ein `!` |

Eine Aktion ohne eines davon erhält den Namen der Datei an ihrem Ende angefügt: `cp` wird zu `cp name`.

## Gruppe markieren

`Gray +` markiert die Dateien des Panels, die zu einer [Dateimaske](#dateimasken) passen, und `Gray -` hebt ihre
Markierung auf. Im Menü *Panel* sind das auch *Gruppe markieren* und *Gruppe demarkieren*.

![Der Dialog Markieren mit einer Dateimaske und der Option Maske umkehren](shots/select-group.svg)

*Maske umkehren* dreht die Maske um: Die Dateien, auf die sie nicht passt, werden markiert oder demarkiert.

## Spalten einrichten

`Alt+K` oder *Panel > Spalten einrichten* wählt, was die ausführliche Ansicht neben jedem Namen zeigt: *Größe*,
*Attribute*, *Links*, *Eigentümer* und *Datum*.

![Der Dialog Spalten einrichten, mit Größe und Datum angekreuzt](shots/columns-setup.svg)

- *OK* zeigt die angekreuzten Spalten.
- *Kurz* zeigt nur Namen.
- *Voll* zeigt jede Spalte außer *Links*.

Die Spalten, mit denen ein neues Panel beginnt, stehen auf der Seite [Spalten](settings.md#spalten) der
Einstellungen.

## Duplikate suchen

*Panel > Duplikate suchen* sucht unter dem Verzeichnis des Panels nach Dateien mit gleichem Inhalt und listet sie
im Panel auf, wie es eine Suche tut.

![Der Dialog Duplikate suchen: eine Dateimaske für Bilder, eine Mindestgröße und Unterverzeichnisse durchsuchen angekreuzt](shots/find-duplicates.svg)

- *Dateimaske* wählt, welche Dateien verglichen werden.
- *Mindestgröße* lässt kleinere Dateien weg.
- *Unterverzeichnisse durchsuchen* sucht auch in den Verzeichnissen darunter.

Die Gruppen, die den meisten Platz verschwenden, kommen zuerst, und die Dateien einer Gruppe bleiben zusammen, wie
auch immer das Panel sortiert ist. Nichts wird markiert: Markieren Sie die Kopien, die Sie nicht wollen, und
löschen Sie sie mit `F8`. Symbolische Verknüpfungen werden übergangen, und zwei hart verknüpfte Namen derselben
Datei gelten nicht als Duplikate.

## Befehlsausgabe ins Panel

`Alt+Y` oder *Panel > Befehlsausgabe ins Panel* führt einen Shell-Befehl im Verzeichnis des Panels aus und zeigt
die Dateien, die er ausgibt, einen Dateinamen pro Zeile, als Liste des Panels. Das ist für Befehle gedacht, die
„welche Dateien?" beantworten:

![Der Dialog Befehlsausgabe ins Panel mit eingetipptem git ls-files --modified](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Eine Befehlszeile, die mit `|` beginnt, tut dasselbe ohne den Dialog.

## Verzeichnisverlauf

`Alt+BkSp` oder *Panel > Verzeichnisverlauf* listet die Verzeichnisse auf, in denen die Panels waren, das letzte
zuerst. *Gehe zu* öffnet das unter dem Cursor im aktiven Panel, und *Eintrag löschen* entfernt es aus der Liste.

![Der Dialog Verzeichnisverlauf: sieben Verzeichnisse, das zuletzt besuchte zuerst, und die Schaltflächen Gehe zu, Eintrag löschen und Abbrechen](shots/directory-history.svg)

## Ein Verzeichnis merken

*Panel > Für dieses Verz. merken* behält die Sortierung, die Ansicht und die Dateimaske, die das Panel jetzt zeigt,
und verwendet sie, wann immer ein Panel in diesem Verzeichnis ist. *Auch für Unterverzeichnisse* zeigt jedes
Verzeichnis darunter auf dieselbe Weise, es sei denn, eines ist für sich selbst gemerkt.

*Liste gemerkter Verz.* zeigt die gemerkten Verzeichnisse. `Enter` geht zu einem, und `Del` vergisst es.
