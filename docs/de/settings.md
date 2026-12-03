# Einstellungen

*Optionen > Einstellungen* enthält alle Einstellungen auf fünfzehn Seiten. `Ctrl+PgUp` und `Ctrl+PgDn` wechseln
die Seite; die Einträge unter *Optionen > Konfiguration* und *Optionen > Dateimanager* öffnen das Dialogfeld auf
ihrer eigenen Seite. Wenn die Maus auf einer Option ruht, wird angezeigt, was sie bewirkt.

*OK* übernimmt die Änderungen sofort und schreibt sie in `navigator.ini`. *Abbrechen* verwirft sie.

![Das Dialogfeld Einstellungen auf seiner Seite Bestätigungen, oben die Reiter der Seiten](shots/settings.svg)

## System

![Das Dialogfeld Einstellungen auf seiner Seite System: die Optionen, das Temporärverzeichnis, das Verhalten bei einem unerwarteten Fehler, die Stillstandsmeldung und der Root-Zugriff](shots/settings-system.svg)

- *Interner Editor* und *Interner Betrachter*: `F4` und `F3` verwenden Navigators eigenen Editor und Betrachter.
  Ausgeschaltet starten sie das in `$EDITOR` bzw. `$PAGER` genannte Programm.
- *System-Zwischenablage*: Kopieren in die und Einfügen aus der Zwischenablage des Desktops. Ausgeschaltet führt
  Navigator eine eigene Zwischenablage.
- *Versteckte Dateien zeigen*: Ein neues Panel zeigt versteckte Dateien. `Ctrl+H` schaltet ein einzelnes Panel um.
- *Sync nach Kopieren*: Jede kopierte Datei wird erst auf die Festplatte durchgeschrieben, bevor sie als fertig
  gilt.
- *Internes Terminal*: `Ctrl+O` zeigt die Konsole innerhalb von Navigator. Ausgeschaltet wird das ganze Terminal
  an die Shell übergeben.
- *Befehlsfenster groß* und *Befehlsfenster modal*: wie sich ein Befehl öffnet, der in einem eigenen Fenster
  läuft.
- *Temporärverzeichnis*: wohin temporäre Dateien kommen. Leer bedeutet `$TMPDIR`.
- *Unerwartete Fehler*: Ein unerwarteter Fehler zeigt entweder eine Meldung mit seinen Einzelheiten an, oder er
  beendet Navigator und gibt sie aus.
- *Stillstand melden nach*: wie viele Sekunden Navigator nicht reagieren darf, bevor der Grund in `errors.log`
  geschrieben wird.
- *Root-Zugriff*: wie ein Schritt, dem die Berechtigung verweigert wurde, erneut als root ausgeführt werden kann:
  über `sudo`, über `pkexec` oder nie.
- *Root offen halten*: wie viele Minuten der Root-Zugriff nach seiner letzten Verwendung offen bleibt. Siehe
  [Als root arbeiten](as-root.md).

## Start

![Das Dialogfeld Einstellungen auf seiner Seite Start: die Optionen für Start und Beenden](shots/settings-startup.svg)

- *Benutzermenü starten*: Das Benutzermenü (`F2`) öffnet sich, wenn Navigator startet.
- *Verlauf löschen*: Nicht angeheftete Verlaufseinträge werden bei jedem Start entfernt.
- *Nach 1 Std. Inaktivität beenden*: Navigator beendet sich nach einer Stunde ohne Tastendruck oder Klick.
- *Desktop autom. speichern*: Die Fenster werden beim Beenden gespeichert und beim nächsten Start
  wiederhergestellt.
- *Verzeichnis merken*: Das aktive Panel behält sein Verzeichnis nach einem Befehl und in einem
  wiederhergestellten Desktop.

## Oberfläche

![Das Dialogfeld Einstellungen auf seiner Seite Oberfläche: die Optionen des Bildschirms, Verlaufsgröße und Tooltip-Verzögerung sowie Sprache, Farben, Glyphen, Häkchen, Textrichtung, Reiter und Fensterleiste](shots/settings-interface.svg)

- *Uhr*, *Menüleiste ausblenden*, *Statuszeile ausblenden*: die Uhr in der Menüleiste, die Menüleiste selbst bis
  `F10` und die Tastenleiste in der untersten Zeile.
- *ESC: Benutzerbild*: `Esc` in einer leeren Befehlszeile zeigt die Konsole bis zum nächsten Tastendruck.
- *Kommandozeile ausblenden* und *Kommandozeile autom. ausbl.*: die Befehlszeile immer ausblenden oder solange sie
  leer ist.
- *Blockcursor beim Einfügen*: ein Blockcursor in der Befehlszeile.
- *Editor-Position merken* und *Betrachter-Position merken*: Eine Datei öffnet sich wieder in dem Fenster und an
  der Stelle, an der sie verlassen wurde.
- *Editierverlauf*, *Ansichtsverlauf*, *Verzeichnisverlauf*: die Listen führen, die `Alt+PgUp`, `Alt+PgDn` und
  `Alt+Backspace` anzeigen.
- *Verlaufsgröße*: wie viele Einträge jede Verlaufsliste behält.
- *Tooltip-Verz. (ms)*: wie lange die Maus ruhen muss, bevor ein Tooltip erscheint; 0 für keinen.
- *Sprache*: die Sprache der Beschriftungen und Meldungen.
- *Farben*: wie viele Farben an das Terminal gesendet werden.
- *Glyphen*: welche Zeichen die Schrift des Terminals vermutlich hat: reines ASCII, Unicode oder die Symbole einer
  Nerd Font.
- *Hinter Dialog abdunkeln*: Was hinter einem Dialog liegt, wird blass gezeichnet.
- *Häkchen*: wie Kontrollkästchen und Optionsfelder gezeichnet werden.
- *Textrichtung*: von links nach rechts, von rechts nach links oder so, wie die Sprache gelesen wird.
- *Reiterlage*: wo dieses Dialogfeld seine Reiter zeigt.
- *Fensterleiste*: ob die offenen Fenster in der Menüleiste aufgeführt werden, mit Nummer oder mit ihren Titeln.

## Bestätigungen

Jedes Kästchen lässt Navigator vor der Aktion nachfragen: beim Löschen einer Datei, beim Löschen mehrerer, beim
Löschen eines nicht leeren Verzeichnisses, beim Löschen schreibgeschützter Dateien, beim Anlegen eines
Verzeichnisses, das ein Kopiervorgang nennt, bei Drag-and-Drop, beim Beenden, beim Speichern im Editor, beim
Löschen eines Lesezeichens und beim Schließen eines Befehlsfensters, dessen Befehl noch läuft.

## Schoner

![Das Dialogfeld Einstellungen auf seiner Seite Schoner: die aktiven und verfügbaren Bildschirmschoner und die Zeit, bevor einer startet](shots/settings-savers.svg)

Ein Bildschirmschoner übernimmt den Bildschirm nach einer Zeit ohne Tastendruck oder Klick.

- *Aktive Schoner* wechseln sich ab. *Hinzufügen* übernimmt einen aus *Verfügbare Schoner*, und *Entfernen* nimmt
  ihn wieder heraus.
- *Zeit* gibt an, wie lange gewartet wird, oder *Nie*.
- *Maus ruft Schoner auf*: Wird der Mauszeiger in die obere rechte Ecke bewegt, startet sofort ein Schoner;
  solange er in der unteren rechten Ecke steht, startet keiner.

## Land

![Das Dialogfeld Einstellungen auf seiner Seite Land: das Datumsformat, die Uhrzeit, der erste Wochentag, der Kalender und ein Beispiel](shots/settings-country.svg)

- *Datumsformat*: die Reihenfolge, in der Daten geschrieben werden, oder *Benutzerdef.* mit dem in der Zeile
  *Eigenes Format* ausgeschriebenen Format.
- *Zeit*: eine 12-Stunden- oder 24-Stunden-Uhr.
- *Woche beginnt*: der erste Tag der Woche in Kalendern.
- *Kalendersystem* und *Kalenderansicht*: welchen Kalender das Kalenderfenster zeigt und ob er neben dem
  gregorianischen steht.

*Beispiel* zeigt ein Datum und eine Uhrzeit wie gewählt geschrieben.

## Editor/Betrachter

![Das Dialogfeld Einstellungen auf seiner Seite Editor/Betrachter: die Optionen des Editors und des Betrachters, die Ränder, Tabgröße, Zeilentrenner und Ersatzkodierung](shots/settings-editor-viewer.svg)

Womit ein neues Editor- oder Betrachterfenster beginnt. Die meisten Optionen des Editors lassen sich für ein
einzelnes Fenster über sein Menü *Optionen* umschalten.

Optionen des Editors:

- *Sicherungsdateien*: Beim Speichern mit `F2` bleibt die alte Datei als `NAME.bak` erhalten.
- *Backspace rückt aus*: `Backspace` in den führenden Leerzeichen springt auf den Einzug einer Zeile darüber
  zurück.
- *Auto-Klammern*: Wer `(`, `{` oder `[` tippt, bekommt auch das Gegenstück.
- *Auto-Einzug*: `Enter` rückt die neue Zeile so ein wie die darüber.
- *Auto-Umbruch* und *Blocksatz bei Umbruch*: Eine über den rechten Rand hinaus getippte Zeile wird umbrochen, und
  die zurückbleibende Zeile wird bis zum Rand gedehnt.
- *Vertikale Blöcke*: Blöcke werden als Spalten markiert.
- *Optimales Füllen*: Leerzeichen, die bis zu einem Tabstopp reichen, werden als Tabulator geschrieben.
- *Zeile hervorheben* und *Spalte hervorheben*: Zeile und Spalte des Cursors werden hervorgehoben.
- *Dauerhafte Blöcke*: Der Block bleibt markiert, wenn sich der Cursor bewegt. *Blöcke überschreiben*, wenn diese
  Option aus ist: Tippen und Einfügen ersetzen den Block.
- *Exklusiv öffnen*: Der Editor hält eine Sperre auf seiner Datei, die andere Programme sehen können.
- *Tab-Taste fügt Tabs ein*: `Tab` fügt ein Tabulatorzeichen ein, keine Leerzeichen.
- *Zeilennummern*: Die Zeilen werden am linken Rand nummeriert.
- *Sprachserver*: Ein neuer Editor öffnet seinen Text beim [Sprachserver](editor.md#sprachserver), den
  `lsp.ini` dafür nennt. Standardmäßig aus, da dies ein Programm startet.
- *Optionsleiste*: Der untere Rahmen zeigt die Optionen des Fensters, und ein Klick schaltet eine um.

Optionen des Betrachters: *Hex-Modus* öffnet Dateien hexadezimal, *Zeilenumbruch* bricht lange Zeilen um, und
*Optionsleiste* wirkt wie beim Editor.

- *Linker Rand*, *Rechter Rand*, *Absatz*: die Ränder für die [Absatzformatierung](editor.md#ränder).
- *Tabgröße*: die Breite eines Tabulators.
- *Zeilentrenner (Editor)*: das Zeilenende, das eine neue Datei erhält.
- *Ersatzkodierung*: als was der Editor eine Datei liest, die nicht UTF-8 ist.

## Betrachtertypen

![Das Dialogfeld Einstellungen auf seiner Seite Betrachtertypen: jede Dateiart, die F3 besonders darstellt, mit einem Kästchen zum Umschalten und ihren Dateimasken](shots/settings-viewer-types.svg)

Welche Dateien `F3` anders als ihren Text darstellt: Markdown, reStructuredText und HTML als Seite, PDF als seinen
Text, Bilder als Bilder, CSV und TSV als Tabelle und strukturierte Dateien (JSON, YAML, TOML, XML) als Baum.
Jede Art hat ein Kästchen zum Einschalten und eine Zeile mit [Dateimasken](panels.md#dateimasken), die angibt, für
welche Dateien sie gilt. *SQLite-Datenbanken* ist die Maske für Dateien, die als Datenbank geöffnet werden.

## Dateipanels

![Das Dialogfeld Einstellungen auf seiner Seite Dateipanels: Verhalten und Anzeigeoptionen der Panels, die rechte Maustaste und das Merken von Verzeichniseinstellungen](shots/settings-file-manager.svg)

Verhalten:

- *Auto-Verz.-Wechsel*: Das Panel folgt dem Cursor im Baum daneben.
- *Drag-and-Drop aus Spalten*: Dateien können mit der Maus aus einem Panel herausgezogen werden.
- *Signal nach Kopieren*: Die Glocke des Terminals ertönt, wenn ein Kopiervorgang endet.
- *ENTER öffnet Archiv*: `Enter` auf einem Archiv betritt es wie ein Verzeichnis.
- *ENTER hängt Abbilder ein*: `Enter` auf einer `.iso`- oder `.img`-Datei hängt sie ein und öffnet sie.
- *LEERTASTE markiert*, *DEL löscht Datei(en)*, *BS - ins Oberverzeichnis*: Diese Tasten wirken auf das Panel,
  solange die Befehlszeile leer ist.
- *←/→-Tasten nutzen*: Die Pfeiltasten, `Home` und `End` bearbeiten eine Befehlszeile, die Text enthält.
  Ausgeschaltet tun sie das mit `Shift`.
- *Panels automatisch auffrischen*: Ein Panel liest sein Verzeichnis neu ein, wenn es sich auf der Festplatte
  ändert.
- *F8 in den Papierkorb*: `F8` verschiebt Dateien in den Papierkorb, statt sie zu löschen.
- *Andere Dateien an Desktop*: `Enter` auf einer Datei, für die kein Programm festgelegt ist, öffnet sie in der
  Anwendung des Desktops.
- *Zur letzten Cursorposition*: Bei der Rückkehr in ein Verzeichnis steht der Cursor dort, wo er verlassen wurde.
- *Miller-Spaltenbreite*: die Breite einer Spalte in der Miller-Ansicht.

Anzeige:

- *Spaltentitel*: eine Überschriftenzeile über den Spalten.
- *Info-Trenner*: eine Linie über den Summen unter der Liste.
- *Markierzeichen* und *Zeichen*: Eine markierte Datei wird mit einem Zeichen gekennzeichnet, und mit welchem.
- *Linkziel zeigen*: Eine Zeile unter dem Panel zeigt, wohin eine symbolische Verknüpfung zeigt.
- *Options-Flags*: Der untere Rahmen zeigt die Optionen des Panels, und ein Klick schaltet eine um.
- *Git-Status*: In einem Git-Arbeitsbaum der Status jeder Datei und der Branch im Titel.

*Rechte Taste* wählt, was die rechte Maustaste in einem Panel tut: das Kontextmenü öffnen oder Dateien markieren.
*Verzeichniseinstellungen merken* wählt, welche Verzeichnisse ihre eigene Sortierung, Ansicht, Spalten und
Dateimaske behalten.

## Infopanel

![Das Dialogfeld Einstellungen auf seiner Seite Infopanel: die Zeilen, die das Infopanel zeigt, alle angehakt](shots/settings-drive-info.svg)

Welche Zeilen das Infopanel (`Ctrl+L`) zeigt: den Namen des Verzeichnisses, seine Summen, die Datei unter dem
Cursor, Mediendetails, Größe, freien Platz und Bezeichnung des Datenträgers, den Arbeitsspeicher des Rechners und
die Informationsdatei des Verzeichnisses.

## Panel-Vorgaben

![Das Dialogfeld Einstellungen auf seiner Seite Panel-Vorgaben: die Sortierung, die Zeilen unter der Liste, das linke Panel und der Panelmodus](shots/settings-panel-defaults.svg)

Wie die Panels eines neuen Dateimanagers beginnen.

- *Sortierung* und *Umgekehrt*: die Reihenfolge, in der Dateien aufgeführt werden.
- *Verz.-Größe*: Die Größe jedes Verzeichnisses wird ermittelt und angezeigt.
- *Aktuelle Datei*, *Markierte Dateien*, *Summen*, *Freier Platz*: die Zeilen unter der Liste.
- *Dateien hervorheben*: Dateien werden nach ihrem Typ eingefärbt.
- *Ausführbare vorn* und *Archive vorn*: Diese Dateien werden vor den anderen aufgeführt.
- *Linkes Panel im neuen Manager ist*: ein Dateipanel, das Infopanel, ein Baum oder nichts.
- *Panelmodus*: die einfache, die ausführliche oder die Listenansicht.

## Spalten

![Das Dialogfeld Einstellungen auf seiner Seite Spalten: die Spalten für die Festplatte, für eine Dateisuche und für ein Archiv](shots/settings-column-defaults.svg)

Welche Spalten ein Panel in seiner ausführlichen Ansicht zeigt, getrennt für drei Arten von Listen. `Alt+K` ändert
sie für ein einzelnes Panel; siehe [Spalten einrichten](panels.md#spalten-einrichten).

- *Laufwerk*: ein Verzeichnis auf der Festplatte oder einem Server. Die Spalten sind *Größe*, *Attribute*, *Links*
  (wie viele Namen die Datei hat), *Eigentümer* und *Datum*.
- *Dateisuche*: die Liste, mit der [Datei suchen](panels.md#datei-suchen) ein Panel füllt. Dieselben Spalten.
- *Archive*: innerhalb eines Archivs. *Originalgröße*, *Gepackt*, *Rate* (wie stark gepackt wurde), *Attribute*,
  *Eigentümer* und *Datum*.

## Hervorhebung

![Das Dialogfeld Einstellungen auf seiner Seite Hervorhebung: die Dateimasken der fünf Gruppen, die die Panels einfärben](shots/settings-highlight-groups.svg)

Die [Dateimasken](panels.md#dateimasken) der fünf Gruppen, die die Panels einfärben: *Bilder*, *Audio und Video*,
*Dokumente*, *Quellcode* und *Temporäre Dateien*. Eine Datei, die auf die Maske einer Gruppe passt, wird in der
Farbe dieser Gruppe aufgeführt, solange *Dateien hervorheben* für das Panel angehakt ist. Die Farben selbst gehören
zum Thema und werden unter *Optionen > Farben* geändert ([Farben](customizing.md#farben)).

Diese Gruppen färben Namen in den Panels; welche Farben der Text innerhalb einer Datei im Betrachter und im Editor
erhält, wird in `highlight.ini` festgelegt ([Syntaxhervorhebung](editor.md#syntaxhervorhebung)).

## Kommunikation

![Das Dialogfeld Einstellungen auf seiner Seite Kommunikation: die Zeiten der Verbindungen, abgerufene Dateien, die Desktop-Integration, ssh-Optionen und Benachrichtigungen](shots/settings-remote.svg)

- *Keep-alive alle*: wie oft eine Nachricht gesendet wird, um eine Verbindung zu einem Server offen zu halten.
- *Verbinden wartet*: wie lange auf die Antwort eines Servers gewartet wird.
- *Untätige Verb. trennen nach*: wie lange eine unbenutzte Verbindung offen bleibt.
- *Auf Änderungen prüfen alle*: wie oft ein Verzeichnis auf einem Server auf Änderungen geprüft wird.
- *Vom Programm geänderte Datei geht zurück*: ob eine solche Datei erneut hochgeladen wird: nach Nachfrage, immer
  oder nie.
- *Desktop-Integration*: welche Dienste welches Desktops für Datenträger, Verbindungen und das Öffnen von Dateien
  verwendet werden.
- *ssh-Optionen der Remote-Shell*: Wörter, die an den `ssh`-Befehl jeder Remote-Shell angehängt werden.
- *Bei unbeobachtetem Ende langer Vorgänge benachrichtigen*: wie dem Desktop mitgeteilt wird, dass ein langer
  Vorgang beendet ist, während das Terminal im Hintergrund war.

## Werkzeuge

![Das Dialogfeld Einstellungen auf seiner Seite Werkzeuge: die Identitätsdateien von age und wie oft Prozessliste, Dienste und Systemmonitor lesen](shots/settings-tools.svg)

- *age-Identitätsdateien*: die Schlüsseldateien, mit denen `age` entschlüsselt.
- *Prozessliste liest alle*, *Dienste lesen alle*, *Systemmonitor liest alle*: wie oft sich diese Fenster
  auffrischen.
- *Dienstverwaltung*: mit welcher Dienstverwaltung das Fenster Dienste spricht.
- *Journalzeilen in F3*: wie viel vom Protokoll eines Dienstes `F3` zuerst öffnet.
