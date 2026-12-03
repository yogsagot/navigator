# Dateioperationen

Kopieren, Verschieben, Verknüpfen, Teilen und Kodieren wirken auf die Auswahl: die markierten Dateien des aktiven
Panels oder die Datei unter dem Cursor, wenn nichts markiert ist. Die meisten schlagen das Verzeichnis des anderen
Panels als Ziel für das Ergebnis vor.

## Kopieren und verschieben

`F5` kopiert die Auswahl, `F6` benennt sie um oder verschiebt sie. Beide öffnen denselben Dialog: eine Zeile für das
Ziel, die Kopiermodi und vier Optionen.

![Der Dialog Kopieren: wohin kopiert wird, was mit bereits vorhandenen Dateien geschieht, und vier Optionen](shots/copy.svg)

### Wohin

Was Sie in die Zeile eingeben, entscheidet, was geschieht:

| Eingabe | Bedeutung |
|---|---|
| Ein vorhandenes Verzeichnis oder ein Name, der auf `/` endet | Die Dateien kommen in dieses Verzeichnis |
| Ein Name mit `*` oder `?` | Jede Datei wird am Ziel nach dieser Maske umbenannt |
| Ein anderer Name, wenn eine Datei ausgewählt ist | Der neue Name der Datei |
| Ein anderer Name, wenn mehrere Dateien ausgewählt sind | Ein Verzeichnis, das angelegt und in das kopiert wird |

Eine Maske wird auf Namen und Erweiterung getrennt angewendet: `*.bak` gibt jeder Datei die Erweiterung `bak`. Eine
Maske ohne Punkt deckt den ganzen Namen ab, `*` lässt also jeden Namen, wie er ist.

`F10` oder die Schaltfläche *Baum* wählt das Verzeichnis aus einem Baum. `Down` in der Zeile öffnet den Verlauf der
Orte, an die Sie früher kopiert haben.

### Was mit bereits vorhandenen Dateien geschieht

| Modus | Wirkung |
|---|---|
| *Alle vorhandenen überschreiben* | Ersetzt sie ohne Rückfrage |
| *An alle vorhandenen Dateien anhängen* | Hängt jede Datei an das Ende der bereits vorhandenen an |
| *Vor Überschreiben fragen* | Fragt bei jeder einzelnen. Die Antwort kann für alle übrigen gelten |
| *Alle vorhandenen überspringen* | Lässt sie unberührt und kopiert die anderen |
| *Ältere aktualisieren* | Ersetzt eine Datei nur, wenn die kopierte neuer ist |

Bei der Rückfrage können Sie der Kopie mit *Umbenennen* stattdessen einen anderen Namen geben.

### Optionen

- *Freien Platz prüfen* bricht vor dem Kopieren ab, wenn am Ziel zu wenig Platz ist.
- *Attribute erhalten* übernimmt Berechtigungen, Besitzer und Zeiten auf die Kopien. Was nicht übernommen werden
  konnte, wird gemeldet; die Kopie selbst gelingt trotzdem.
- *Symlinks folgen* kopiert das, worauf eine Verknüpfung zeigt, nicht die Verknüpfung selbst.
- *Quelldateien entfernen* löscht die Originale, sobald sie kopiert sind, und macht die Kopie so zu einer
  Verschiebung.

Modus und Optionen bleiben gespeichert, bis Sie Navigator beenden.

### Während des Kopierens

Der Fortschrittsdialog zeigt die Geschwindigkeit und die verbleibende Zeit. *Hintergrund* schickt die Kopie fort,
damit Sie weiterarbeiten können: In der Menüleiste erscheint ein Prozentwert, und ein Klick darauf holt den Dialog
zurück. Hat die Kopie währenddessen eine Frage, zeigt der Prozentwert ein `?` und wartet auf Sie. *Stoppen* fragt
nach, bevor die Kopie abgebrochen wird.

Kopierte Dateien verlieren ihre Markierung; übersprungene behalten sie.

`Ctrl+Z` nimmt die Kopie zurück; siehe [Rückgängig](#rückgängig).

## Verzeichnis erstellen

`F7` erstellt ein Verzeichnis im aktiven Panel. Geben Sie einen Pfad wie `a/b/c` ein, um jedes Verzeichnis auf dem
Weg anzulegen, oder mehrere durch `;` getrennte Namen, um mehrere anzulegen.

![Der Dialog Verzeichnis erstellen mit einer Zeile für den Namen](shots/make-directory.svg)

## Schnell umbenennen

`Shift+F6` oder *Datei > Umbenennungs-Werkzeuge > Schnell umbenennen* fragt in einem kleinen Dialog nach dem neuen
Namen der Datei unter dem Cursor. Die Datei wird an ihrem Ort umbenannt; um eine Datei zu verschieben oder mehrere
nach einer Maske umzubenennen, verwenden Sie `F6`.

## Mehrfach umbenennen

`Alt+A` oder *Datei > Umbenennungs-Werkzeuge > Mehrfach umbenennen* benennt die markierten Dateien nach einem Muster
um. Die Liste in der unteren Hälfte zeigt jeden neuen Namen, bevor etwas geschieht, und die Zeile darunter sagt, was
nicht stimmt, wenn ein Name nicht verwendet werden kann: ein leerer Name, ein Name mit `/`, zwei Dateien mit
demselben Namen oder ein Name, der bereits vergeben ist.

![Der Dialog Mehrfach umbenennen: die Masken, Suchen und Ersetzen, Optionen, der Zähler und die Liste der alten und neuen Namen](shots/multi-rename.svg)

Ein neuer Name entsteht in drei Schritten.

**Die Masken.** *Namensmaske* bildet den Namen, *Erweiterungsmaske* die Erweiterung. Text wird übernommen, wie er
ist, und ein Platzhalter in eckigen Klammern wird ersetzt:

| Platzhalter | Steht für |
|---|---|
| `[N]` | Den alten Namen ohne Erweiterung |
| `[N3]` | Sein drittes Zeichen |
| `[N2-5]` | Sein zweites bis fünftes Zeichen |
| `[N2-]` | Ab dem zweiten Zeichen |
| `[N2,4]` | Vier Zeichen ab dem zweiten |
| `[N-3-]` | Die letzten drei Zeichen |
| `[E]` | Die alte Erweiterung, auf dieselben Arten zugeschnitten |
| `[P]` | Den Namen des Verzeichnisses, in dem die Datei liegt, auf dieselben Arten zugeschnitten |
| `[C]` | Einen Zähler aus *Zähler*, *Schritt* und *Ziffern* |
| `[C10+5:3]` | Einen Zähler, der bei 10 beginnt, in Schritten von 5 zählt und drei Ziffern hat: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Änderungsdatum und -zeit der Datei |
| `[[]` `[]]` | Ein `[` und ein `]` |

Eine leere Erweiterungsmaske lässt den Namen ohne Punkt.

**Suchen und Ersetzen.** *Suchen nach* und *Ersetzen durch* wirken auf den ganzen Namen, den die Masken gebildet
haben.

- *Regulärer Ausdruck* versteht den Suchtext als regulären Ausdruck; der Ersatz kann dann `\1` für eine Gruppe
  verwenden.
- *Groß/Klein beachten* unterscheidet Groß- und Kleinbuchstaben.
- *Nur erster Treffer* ersetzt in jedem Namen nur einen Treffer statt aller.

**Schreibweise.** *Unverändert*, *klein*, *GROSS*, *Wortanfänge* oder *Nur erster*.

*Namen bereinigen* repariert Namen vor den drei Schritten: Bytes, die kein UTF-8 sind, werden in der gewählten
*Codepage* gelesen, Steuerzeichen werden zu `_`, und Namen in einem Verzeichnis, die sich nur in der Groß- und
Kleinschreibung unterscheiden, werden nummeriert.

Eine Datei, deren Name gleich bleibt, wird nicht angetastet. Namen, die unter den Dateien getauscht werden, `a` zu
`b` und `b` zu `a`, werden richtig umbenannt.

### Namen, die bereinigt werden müssen

*Datei > Umbenennungs-Werkzeuge > Fehlerhafte Namen markieren* markiert jede Datei im Panel, deren Namen *Namen
bereinigen* ändern würde: einen Namen, der kein gültiges UTF-8 ist, einen in zerlegter Unicode-Form, einen mit einem
Steuerzeichen darin, und Namen, die sich von einem anderen nur durch Groß- und Kleinschreibung unterscheiden.
`Alt+A` mit angekreuztem *Namen bereinigen* benennt sie dann um.

## Löschen

`F8` oder `Del` bei leerer Befehlszeile löscht die Auswahl nach einer Rückfrage. `Shift+F8`, `Shift+Del` oder
*Datei > Einzelne Datei löschen* löscht die Datei unter dem Cursor, gleich was markiert ist.

![Der Dialog Löschen fragt, ob eine Datei gelöscht werden soll, mit der Option Rekursiv löschen](shots/erase.svg)

- *Rekursiv löschen* löscht Verzeichnisse mit ihrem gesamten Inhalt, ohne für jedes einzeln zu fragen.
- *In den Papierkorb* wird angezeigt, wenn der [Papierkorb](drives.md#der-papierkorb) verwendet wird. Ist es nicht
  angekreuzt, werden die Dateien endgültig gelöscht.

Ohne *Rekursiv löschen* werden Sie bei einem Verzeichnis gefragt, das nicht leer ist, und bei Dateien, auf die Sie
nicht schreiben dürfen; jede Frage lässt sich für alle übrigen beantworten. Welche Fragen überhaupt gestellt werden,
legt die Seite [Bestätigungen](settings.md#bestätigungen) der Einstellungen fest.

Ein langes Löschen lässt sich wie eine Kopie in den Hintergrund schicken.

## Rückgängig

`Ctrl+Z` oder *Datei > Dateioperation rückgängig* nimmt die letzte Dateioperation zurück und bei erneutem Drücken
die davor, bis zu fünfzig. Es sagt, was es tun wird, und fragt vorher.

| Operation | Was Rückgängig tut |
|---|---|
| Eine Kopie, `F5` oder ein Einfügen | Entfernt, was die Kopie angelegt hat, aber nur die Dateien, die sich seitdem nicht geändert haben: auf der Festplatte in den Papierkorb, anderswo endgültig |
| Ein Verschieben, `F6` oder Ausschneiden und Einfügen | Verschiebt die Dateien zurück |
| Ein Umbenennen, `F6`, `Alt+F6`, `Shift+F6` oder `Alt+A` | Stellt die alten Namen wieder her |
| Löschen in den [Papierkorb](drives.md#der-papierkorb) | Stellt die Dateien aus dem Papierkorb wieder her |
| Das neue Verzeichnis von `F7` | Entfernt es, wenn es noch leer ist |

Eine Datei, die eine Kopie oder ein Verschieben ersetzt hat, ist endgültig verloren, und die Rückfrage nennt, wie
viele es waren. Endgültiges Löschen, Attribute und Verknüpfungen lassen sich nicht zurücknehmen, ebenso wenig eine
Kopie oder ein Verschieben in ein Archiv hinein oder aus ihm heraus. Die Liste der Operationen gilt, bis Navigator
beendet wird, und wird von allen Dateimanager-Fenstern geteilt. Solange die Befehlszeile Text enthält, bleibt
`Ctrl+Z` der Befehlszeile überlassen.

## Dateiattribute

`Alt+E` ändert die Attribute der Auswahl. Nur was Sie ändern, wird angewendet, sodass Dateien, die sich in anderem
unterscheiden, ihre Unterschiede behalten. *Rekursiv* wendet die Änderung auch auf alles in den Verzeichnissen an.

![Der Dialog Dateiattribute auf seiner Seite Modus: die Berechtigungsbits, der oktale Modus, Benutzer, Gruppe und Datum](shots/file-attributes.svg)

- *Modus* enthält die Berechtigungen: ein Raster aus Lesen, Schreiben und Ausführen für Besitzer, Gruppe und andere,
  dasselbe als Oktalzahl, Besitzer und Gruppe sowie Datum und Uhrzeit. Im Raster kreuzen `R`, `W` und `X` eine ganze
  Zeile an.
- *ACL* listet die Zugriffssteuerungseinträge über den Modus hinaus auf und fügt sie hinzu, bearbeitet und entfernt
  sie.
- *Xattrs* listet die erweiterten Attribute auf.
- *Flags* enthält die Flags des Dateisystems, etwa unveränderlich (immutable) und nur anhängen (append-only).

Ein Feld, das `?` zeigt, bedeutet, dass sich die Dateien hier unterscheiden; lassen Sie es unberührt, damit jede
Datei bleibt, wie sie ist.

### ACL-Einträge

*Hinzufügen* und *Bearb.* auf der Seite *ACL* öffnen einen Eintrag. *Typ* sagt, ob er einen Benutzer oder eine
Gruppe nennt, *Name* wählt, welche(n), und *Rechte* sind *Lesen*, *Schreiben* und *Ausf.*. *Standard, von neuen
Dateien geerbt* macht ihn zu einem Standardeintrag eines Verzeichnisses: Was darin angelegt wird, erbt ihn.

### Erweiterte Attribute

*Hinzufügen* und *Bearb.* auf der Seite *Xattrs* öffnen ein Attribut, seinen *Name* und seinen *Wert*. Ein Wert ist
Text, oder `0x` gefolgt von Hexziffern, oder `0s` gefolgt von Base64. Anführungszeichen um einen Wert halten ihn als
Text.

## Verknüpfungen

`Shift+F5` erstellt Verknüpfungen zur Auswahl in dem Verzeichnis, das Sie angeben.

![Der Dialog Link erstellen: wohin die Verknüpfung kommt, symbolisch oder hart, und die Option Relativer Link](shots/links.svg)

- *Symbolischer Link* erstellt eine kleine Datei, die den Pfad des Originals enthält. Sie kann auf ein Verzeichnis
  zeigen und auf eine andere Festplatte.
- *Harter Link* gibt einer Datei einen zweiten Namen. Das geht nur bei Dateien und nur innerhalb desselben
  Dateisystems.
- *Relativer Link* schreibt den Pfad relativ zur Verknüpfung, sodass Verknüpfung und Original gemeinsam verschoben
  werden können. Es gilt nur für symbolische Verknüpfungen.

*Datei > Links* bietet mehr: bearbeiten, worauf eine Verknüpfung zeigt, Verknüpfungen relativ oder absolut machen,
defekte Verknüpfungen markieren und alle Namen anzeigen, die eine hart verknüpfte Datei hat.

### Ändern, worauf Verknüpfungen zeigen

*Datei > Links > Linkziel bearbeiten* ändert die ausgewählten symbolischen Verknüpfungen.

- Ist eine Verknüpfung ausgewählt, enthält eine Zeile ihr Ziel zum Bearbeiten. *Relativer Link* schreibt das neue
  Ziel relativ zur Verknüpfung.
- Sind es mehrere, ändern *Suchen nach* und *Ersetzen durch* denselben Teil jedes Ziels, was ein verschobener Baum
  braucht.

*Relativ machen* und *Absolut machen* schreiben das Ziel jeder ausgewählten Verknüpfung in die jeweils andere Form um,
mit derselben Datei als Ziel. *Defekte Links markieren* markiert jede Verknüpfung im Panel, die ins Leere zeigt:
diejenigen, die in der Liste mit `!` gekennzeichnet sind, wenn sie keine Symbole zeigt.

### Alle Namen einer Datei

Eine Datei mit harten Verknüpfungen hat mehrere Namen, womöglich in verschiedenen Verzeichnissen. *Datei > Links >
Harte Links zeigen* findet jeden Namen, den die Datei unter dem Cursor in ihrem Dateisystem hat, und listet sie im
Panel auf, so wie [Datei suchen](panels.md#datei-suchen) auflistet, was es gefunden hat; `Enter` auf `..` führt zurück.
Verzeichnisse, die Sie nicht lesen dürfen, werden übergangen, daher werden womöglich weniger Namen gefunden, als die
Datei hat. Die Spalte *Links* der ausführlichen Ansicht zeigt, wie viele Namen eine Datei hat.

## Teilen und zusammenfügen

*Datei > Teilen/Zusammenfügen* wirkt auf die Datei unter dem Cursor, und der Name der Datei entscheidet, welches von
beiden geschieht.

### Teilen

Jede gewöhnliche Datei wird in Teile namens `NAME.001`, `NAME.002` und so weiter in dem Verzeichnis geteilt, das Sie
angeben.

![Der Dialog Datei aufteilen: wohin die Teile kommen, die Größe eines Teils und die Option Prüfsummendatei](shots/split.svg)

- *Teilgröße* ist die Größe jedes Teils: eine Anzahl Bytes oder eine Zahl gefolgt von `K`, `M` oder `G`, etwa
  `100M` oder `1.44M`.
- *Prüfsummendatei schreiben (.crc)* schreibt zusätzlich `NAME.crc` mit Name, Größe und Prüfsumme der Datei. Damit
  lässt sich die zusammengefügte Datei prüfen.

Eine Datei, die nicht größer als ein Teil ist, wird nicht geteilt. Total Commander, Double Commander und 7-Zip können
diese Teile zusammenfügen.

### Zusammenfügen

Auf einem Teil (`NAME.001`) oder auf der `NAME.crc` eines Satzes setzt der Befehl die Datei in dem Verzeichnis, das
Sie angeben, wieder zusammen. Er liest die Teile der Reihe nach, bis einer fehlt. Mit einer `.crc`-Datei prüft er
auch das Ergebnis; stimmt die Prüfsumme nicht, wird die Datei behalten und Sie werden darauf hingewiesen.

## UU-Kodierung und -Dekodierung

Die UU-Kodierung macht aus jeder Datei reinen Text, der dorthin geschickt werden kann, wo nur Text erlaubt ist.

### Kodieren

`Ctrl+F7` kodiert die Datei unter dem Cursor in `NAME.uue`. Eine große Datei wird in Abschnitten geschrieben, je
einer Datei pro Abschnitt.

![Der Dialog UU-Kodierung: die zu schreibende Datei, die Präfixe, die Prüfsummenstufe, Zeilen je Abschnitt und die Zeilenenden](shots/uu-encode.svg)

- *Präfixe* fügen Zeilen vor den Daten hinzu: Datum und Uhrzeit der Datei, die verwendete Zeichentabelle und
  Statistiken.
- *Prüfsummen* fügt Prüfsummen hinzu, damit Schäden beim Dekodieren gefunden werden können: keine, über die ganze
  Datei, je Abschnitt, je Zeile oder die 64-Bit-Prüfsumme.
- *Zeilen je Abschnitt* gibt an, wie viele Datenzeilen in einen Abschnitt kommen.
- *Zielformat* wählt, wie Zeilen enden: wie unter DOS oder wie unter UNIX.

### Dekodieren

`Ctrl+F8` dekodiert die Datei unter dem Cursor in das Verzeichnis, das Sie angeben. Eine Datei kann mehrere kodierte
Dateien und deren Abschnitte in beliebiger Reihenfolge enthalten.

- *Vorhandene Dateien prüfen* fragt, bevor eine bereits vorhandene Datei ersetzt wird.
- *Fehlermeldungen anzeigen* zeigt jeden in den Daten gefundenen Fehler.
- *Defekte Dateien speichern* schreibt eine Datei auch dann, wenn ihre Daten beschädigt waren.

## Prüfsummen

Eine Prüfsummenliste enthält einen Hashwert für jede Datei, sodass die Dateien später auf Beschädigung oder
Veränderung geprüft werden können.

![Der Dialog Prüfsummen berechnen: fünf Algorithmen, eine Liste oder eine Liste je Datei, und der Name der Liste](shots/checksums.svg)

*Datei > Kodierung > Prüfsummen > Berechnen* berechnet die Hashwerte der markierten Dateien und von allem in einem
markierten Verzeichnis.

- *Algorithmus* ist *MD5*, *SHA-1*, *SHA-256*, *SHA-512* oder *BLAKE2b*.
- *Eine Liste für alle Dateien* schreibt eine Liste mit dem Namen aus der Zeile *Listendatei*. *Jede Datei eigene
  Liste* schreibt neben jede Datei eine Liste.

*Prüfen* liest die markierten Listen oder die Liste unter dem Cursor, berechnet die Hashwerte der darin genannten
Dateien erneut und meldet, wie viele übereinstimmten. Dateien, die nicht übereinstimmten oder fehlen, werden unter
*Probleme* aufgeführt.

Die Listen sind dieselben, die `md5sum`, `sha256sum` und ihre Verwandten schreiben und prüfen, sodass jede Seite die
Listen der anderen prüfen kann. Der Algorithmus einer Liste ergibt sich aus ihrem Namen, etwa `.sha256sum`, `.sha256`
oder `SHA256SUMS`, und sonst aus der Länge ihrer Hashwerte.

## Verschlüsselung

*Datei > Kodierung > Verschlüsselung* verschlüsselt und entschlüsselt Dateien mit GnuPG (`gpg`) oder `age`. Ein
Programm, das nicht installiert ist, ist ausgegraut.

![Der Dialog Dateien verschlüsseln: das Programm, eine Passphrase oder die Schlüssel der Empfänger, und zwei Optionen](shots/encryption.svg)

*Verschlüsseln* wirkt auf die markierten Dateien und auf alles in einem markierten Verzeichnis. Jede Datei wird neben
sich als `NAME.gpg` oder `NAME.age` geschrieben.

- *Programm* ist *GnuPG (gpg)* oder *age*.
- *Verschl. für* eine *Passphrase*, die zweimal eingegeben wird, oder für *Schlüssel der Empfänger*. Empfänger werden
  durch Leerzeichen getrennt: Schlüssel-IDs oder Fingerabdrücke für gpg, Schlüssel oder Schlüsseldateien für age.
  *Schlüssel* wählt aus den Schlüsseln von gpg.
- *ASCII-Armor* schreibt die verschlüsselten Dateien als Text; gpg nennt sie `NAME.asc`.
- *Originale löschen* entfernt jede Datei, sobald ihre verschlüsselte Kopie geschrieben ist.

*Entschlüsseln* wirkt auf die markierten verschlüsselten Dateien oder die unter dem Cursor und schreibt jede neben
sich zurück, unter ihrem Namen ohne die Endung. Nach einer Passphrase wird nur gefragt, wenn eine Datei eine
braucht, und dann einmal für alle.

## Text umwandeln

*Datei > Kodierung > Text umwandeln* schreibt die markierten Textdateien oder die unter dem Cursor in einer anderen
Kodierung oder mit anderen Zeilenenden neu. Jede Datei wird an Ort und Stelle geändert.

![Der Dialog Textdateien umwandeln: die zu schreibende Kodierung, wie andere Dateien gelesen werden, und die Zeilenenden](shots/convert-text.svg)

- *Kodierung* ist die Kodierung, in der die Dateien geschrieben werden.
- *Nicht-UTF-8 lesen als* ist die Kodierung, die für eine Datei angenommen wird, die kein UTF-8 ist und keine
  Bytereihenfolge-Markierung hat. Ist keine gewählt, wird eine solche Datei nicht angetastet.
- *Zeilenenden*: *Behalten (je Zeile)*, *LF (Unix)*, *CRLF (DOS, Windows)* oder *CR (klassischer Mac)*.
- *Dateizeiten behalten* gibt jeder neu geschriebenen Datei die Zeit, die sie hatte.

Eine Datei, die binär aussieht, eine, deren Text die gewählte Kodierung nicht schreiben kann, und eine sehr große
Datei werden nicht angetastet, und Ihnen wird gesagt, warum. Eine Datei, die unverändert herauskäme, wird nicht
geschrieben.

## Öffnen mit

*Datei > Öffnen mit* öffnet die Datei unter dem Cursor in einer der Anwendungen des Desktops, gewählt aus einer
Liste derer, die ihren Typ verarbeiten, die übliche zuerst.

- *Andere Anwendungen* listet jede andere installierte Anwendung auf.
- *Als Standard setzen* wählt die Anwendung, in der der Typ von nun an geöffnet wird, und öffnet nichts.
- *Befehl...* fragt nach einer eigenen Befehlszeile. `!.!` darin steht für die Datei; fehlt es, kommt der Name der
  Datei ans Ende. Der Befehl läuft in der Konsole, und jede Erweiterung hat einen eigenen Verlauf der verwendeten
  Befehle.

Dazu braucht es `gio` des Desktops oder die Werkzeuge von KDE; siehe *Desktop-Integration* auf der Seite
[Kommunikation](settings.md#kommunikation) der Einstellungen. Eine Datei auf einem Server wird zuerst geholt. Was
eine Anwendung ändert, wird nicht zurückgeschickt; was ein *Befehl...* ändert, schon, sobald der Befehl endet.

`Enter` auf einer Datei, die kein Eintrag in `extensions.ini` übernimmt, öffnet sie ebenfalls in der Anwendung des
Desktops, solange *Andere Dateien an Desktop* auf der Seite [Dateipanels](settings.md#dateipanels) angekreuzt ist.

## Drucken

`Ctrl+F9` oder *Datei > Drucken* druckt die ausgewählten Dateien nach einer Rückfrage. Sie gehen über `lp` an den
Drucker des Systems, oder über `lpr`, wo es kein `lp` gibt; beide drucken auf `$PRINTER` oder dem Standarddrucker.
Verzeichnisse werden übergangen, und jede Datei verliert ihre Markierung, sobald sie an den Drucker gegangen ist. Der
Editor druckt seinen Text mit `F8`.
