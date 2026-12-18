# Versionskontrolle

Das Versionskontroll-Plugin markiert Dateien in den Panels für Arbeitskopien von Mercurial, Subversion und Jujutsu, so
wie das Git-Plugin sie für git markiert. In einem Verzeichnis einer Arbeitskopie bekommt jeder geänderte Eintrag hinter
seinem Namen einen Buchstaben, in den Farben der *VCS*-Einträge von `Optionen > Farben`:

| Buchstabe | Bedeutung |
|---|---|
| `M` | Geändert |
| `A` | Hinzugefügt |
| `D` | Gelöscht oder auf der Festplatte fehlend |
| `R` | Umbenannt oder ersetzt |
| `U` | Im Konflikt |
| `?` | Nicht verfolgt (Mercurial und Subversion; Jujutsu verfolgt jede Datei) |
| `!` | Ignoriert, wenn das in den Einstellungen verlangt ist |

Ein Verzeichnis nimmt den stärksten Buchstaben dessen an, was darunter geändert ist, sodass man eine Änderung von oben
nach unten verfolgen kann.

Die Buchstaben werden gelesen, indem `hg status`, `svn status` oder `jj diff --summary` im Hintergrund läuft, wenn das
Panel sein Verzeichnis liest: Das Panel wartet nicht auf sie, und sie erscheinen einen Augenblick später. Sie werden
jedes Mal neu gelesen, wenn das Panel neu gelesen wird (`Ctrl+R`, nach einem Kopieren, wenn eine Datei gespeichert wird).
In die Arbeitskopie wird nichts geschrieben, und kein Server wird gefragt: Der Status von Subversion ist allein der der
Arbeitskopie. Jujutsu hält zuerst die Änderungen der Arbeitskopie fest, wie es jeder `jj`-Befehl tut.

Der Befehl für jede Art muss installiert sein (`hg`, `svn`, `jj`); ohne ihn zeigen die Arbeitskopien dieser Art einfach
keine Buchstaben.

## Jujutsu und git zusammen

Ein mit `jj git init --colocate` angelegtes Jujutsu-Repository ist zugleich ein git-Repository, und dort erscheinen
die Buchstaben des Git-Plugins. Das Plugin überlässt ein solches Repository git, es sei denn, *colocated_jj* ist
gesetzt; dann wird auch der Buchstabe von Jujutsu gezeigt, links von dem von git.

## Einstellungen

In `navigator.ini`, unter `[plugin_vcs]`:

| Einstellung | Was sie tut |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Jede Art an oder aus (anfangs alle an) |
| `colocated_jj` | Die Buchstaben von Jujutsu in einem Repository, das zugleich ein git-Repository ist (anfangs aus) |
| `show_ignored` | Ignorierte Dateien mit `!` markieren (anfangs aus: in großen Arbeitskopien ist es langsamer) |
