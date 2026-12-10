# Navigator-Hilfe

Navigator ist eine Nachbildung des Zwei-Panel-Dateimanagers DOS Navigator für moderne Terminals. Diese Seiten sind
sein Handbuch: Dieselben Dateien zeigt `F1` innerhalb von Navigator.

## Erste Schritte

Der Bildschirm hat oben eine Menüleiste, zwei [Panels](panels.md) mit Dateien, darunter eine
[Befehlszeile](console.md) und in der untersten Zeile eine Tastenleiste, die angibt, was die Funktionstasten tun.
In einem Terminal, das es meldet, zeigt das Halten von `Alt`, `Ctrl` oder `Shift`, was die Tasten zusammen mit
dieser Taste tun.

| Taste | Wirkung |
|---|---|
| `Tab` | Zwischen den Panels wechseln |
| `Enter` | In ein Verzeichnis wechseln oder eine Datei öffnen |
| `F3`, `F4` | Die Datei [ansehen](viewer.md) oder [bearbeiten](editor.md) |
| `F5`, `F6` | [Kopieren oder umbenennen und verschieben](file-operations.md#kopieren-und-verschieben) |
| `F7` | Ein Verzeichnis anlegen |
| `F8` | Löschen |
| `F10` | Das Menü öffnen |
| `Ctrl+O` | Die [Konsole](console.md) hinter den Fenstern zeigen |
| `Alt+X` | Beenden |
| `F1` | Hilfe zu dem, was Sie gerade tun; siehe [Hilfe zur Hilfe](help.md) |

Jeder Befehl steht in den Menüs, mit seiner Taste daneben. `Alt+Shift+P` findet einen Befehl, wenn Sie einen Teil
seines Namens eintippen.

![Das Menü Datei unter der Menüleiste geöffnet, jeder Befehl mit seiner Taste](shots/file-menu.svg)

## Inhalt

Dateien und Verzeichnisse:

- [Panels](panels.md): Bewegen, Ansichten, Sortieren, Markieren, das Infopanel, Spalten, der Filter, Dateien und
  Duplikate suchen, Listendateien
- [Dateioperationen](file-operations.md): Kopieren und Verschieben, Umbenennen, Löschen, Rückgängig, Attribute,
  Verknüpfungen, Teilen und Zusammenfügen, UU, Prüfsummen, Text umwandeln, Öffnen mit einer anderen
  Anwendung, Drucken
- [Archive](archives.md): die Formate, Öffnen, Testen, ein Archiv erstellen und daraus entpacken
- [Vergleichen](compare.md): Verzeichnisse, das Fenster Synchronisieren, zwei Dateien
- [Verzeichnisbäume](trees.md): der Baum neben einem Panel, Verzeichnis wechseln, das Baumfenster
- [Orte außer der Festplatte](drives.md): Archive, Server, Container, Datenträger, Festplattenabbilder, der
  Papierkorb
- [Als root arbeiten](as-root.md): tun, wofür Ihnen die Berechtigung fehlt, und root-Zugriff
- [Verbindungen](connections.md): die Verbindungsverwaltung, Passwörter, Host-Schlüssel, Portweiterleitungen,
  gespeicherte Verbindungen
- [Lesezeichen](bookmarks.md): die Liste und ihre Tasten

Dateien ansehen und ändern:

- [Der Betrachter](viewer.md): seine Tasten, eine Datei öffnen, Seiten, PDFs und Bilder, Suchen, Zeilen filtern,
  der Datenbaum, Tabellen
- [Der Editor](editor.md): seine Tasten, eine Datei öffnen, Blöcke, Suchen und Ersetzen, zu einer Zeile gehen,
  Ränder, Syntaxhervorhebung
- [Makros](macros.md): aufgezeichnete Tasten und die Makros des Editors

Mit Navigator arbeiten:

- [Die Befehlszeile und die Konsole](console.md): Befehle ausführen, Befehlsfenster, die Verläufe
- [Navigator starten](command-line.md): die Optionen des Befehls `nav`
- [Fenster](windows.md): zwischen Fenstern wechseln, zwei Ansichten eines Textes, Vorgänge im Hintergrund, den
  Desktop speichern, die Fensterliste, die Befehlspalette
- [Dialogfelder](dialogs.md): ihre Tasten und die Auswahl einer Datei
- [Kopieren und Einfügen](clipboard.md): die Tasten, die Zwischenablage-Werkzeuge und was jedes Terminal damit tut
- [Einstellungen](settings.md): jede Seite von Optionen > Einstellungen
- [Tasten und Farben](customizing.md): Tastenbelegung, die Farben eines Themas
- [Das Benutzermenü und Dateizuordnungen](user-menu.md)
- [Plugins](plugins.md): aktivieren, deaktivieren, installieren und entfernen, der Katalog, `nav plugin`

Werkzeuge:

- [Der Rechner](calculator.md): seine vier Gesichter, Ausdrücke und Tasten
- [Extras](utilities.md): die Umgebung, Systeminformationen, der
  Kalender, die Zeichentabelle, SmartPad, das Systemmenü
- [Das Spiel](game.md): seine Tasten, die Top Ten, seine Einrichtung

- [Hilfe zur Hilfe](help.md): Hilfe dort, wo Sie sind, und die Tasten dieses Fensters
