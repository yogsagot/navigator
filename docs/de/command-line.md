# Navigator starten

Der Befehl lautet `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` und `RIGHT` sind die Verzeichnisse, in denen sich die beiden Panels öffnen. Mit einem öffnen sich beide Panels
dort; ohne öffnen sich beide im aktuellen Verzeichnis. Jedes kann die Adresse eines Ortes außerhalb der Festplatte
sein, etwa `sftp://user@host/dir` oder `trash:///`, oder eine, die ein [Plugin](plugins.md) hinzufügt, etwa `ftp://host/`; siehe
[Orte außerhalb der Festplatte](drives.md).

Eine auf der Befehlszeile angegebene Option gilt nur für diese Sitzung. Sie hat Vorrang vor den
[Einstellungen](settings.md) und wird nie in sie zurückgeschrieben.

## Dateien und Orte

| Option | Wirkung |
|---|---|
| `-e FILE`, `--edit FILE` | Öffnet die Datei beim Start im [Editor](editor.md). Geben Sie sie mehrmals an, um mehrere Dateien zu öffnen. Ein Name, der noch nicht existiert, wird beim Speichern angelegt |
| `--config PATH` | Liest und speichert die Einstellungen in einer anderen Datei als `~/.config/navigator/navigator.ini` |
| `--database PATH` | Hält die Verläufe und Lesezeichen in einer anderen Datei als `~/.local/state/navigator/navigator.db` |
| `--version` | Gibt die Version aus und welche Kopie von Navigator installiert ist, und beendet sich |

Die Dateien neben `navigator.ini` -- das [Benutzermenü und die Dateizuordnungen](user-menu.md), die
Tastenbelegungen, die Paletten -- ziehen mit `--config` nicht um: Sie bleiben in `~/.config/navigator`.

## Farben und Zeichen

| Option | Wirkung |
|---|---|
| `--theme NAME` | Verwendet ein anderes Farbschema |
| `--list-themes` | Gibt die Namen der Farbschemata aus und beendet sich |
| `--palette dos` | Zeigt jede Farbe so, wie die VGA-Karte von DOS Navigator sie zeigte, unabhängig vom eigenen Farbschema des Terminals |
| `--palette terminal` | Überlässt die sechzehn Farben dem eigenen Farbschema des Terminals |
| `--reprogram-palette` | Setzt die sechzehn Farben des Terminals auf die von DOS, solange Navigator läuft, für ein Terminal, dem man Farben nicht anders vorgeben kann |
| `--colors DEPTH` | Wie viele Farben das Terminal zeigt: `mono`, `8`, `16`, `256` oder `truecolor`. `auto` richtet sich nach `$COLORTERM` und `$TERM` |
| `--glyphs SET` | Welche Zeichen die Schrift des Terminals darstellt: `ascii` zeichnet Rahmen mit `+` und `-`, `unicode` zeichnet Kästen, `nerd` fügt für eine Nerd Font neben jedem Dateinamen ein Symbol hinzu. `auto` rät |
| `--marks LOOK` | Wie Kontrollkästchen und Optionsfelder aussehen: `dos` ist `[X]` und `(•)`, `brackets` ist `[✓]` und `(●)`, `boxes` hat keine Klammern |
| `--charset NAME` | Der Zeichensatz eines Terminals, das nicht UTF-8 ist, etwa `koi8-r`, `cp866` oder `iso8859-2`. Ohne die Option wird der des Locales verwendet |
| `--graphics HOW` | Wie der Betrachter ein Bild zeichnet: `kitty`, `sixel` oder `none`, um seine Bytes zu zeigen. Ohne die Option wird das Terminal gefragt |
| `--no-dim-modal` | Lässt, was hinter einem Dialogfeld liegt, in voller Farbe statt blass; `--dim-modal` schaltet es wieder ein |

[Tasten und Farben](customizing.md#farben) enthält mehr über Themen.

## Sprache und Richtung

| Option | Wirkung |
|---|---|
| `--language CODE` | Die Sprache der Beschriftungen und Meldungen, etwa `lv`, `ru`, `ja` oder `en`. Ohne die Option gilt die *Sprache* der Einstellungen, sonst `$LANG` |
| `--direction auto` | Spiegelt den Bildschirm, wenn die Sprache von rechts nach links geschrieben wird, etwa Hebräisch oder Arabisch. Ohne die Option gilt die *Textrichtung* der Einstellungen, die anfangs diesen Wert hat |
| `--direction rtl` | Spiegelt den Bildschirm unabhängig von der Sprache, sodass er von rechts nach links gelesen wird |
| `--direction ltr` | Spiegelt den Bildschirm nie |
| `--bidi app` | Navigator setzt Text, der von rechts nach links läuft, selbst, bevor er ihn sendet. Ohne die Option wird das Terminal erkannt und der passende Weg gewählt |
| `--bidi words` | Jedes Wort, das von rechts nach links läuft, wird umgekehrt gesendet, für ein Terminal wie kitty, das es wieder umdreht |

Dieselben Möglichkeiten finden sich auf der Seite [Oberfläche](settings.md#oberfläche) der Einstellungen.

## Wenn etwas schiefgeht

| Option | Wirkung |
|---|---|
| `--on-error dialog` | Ein unerwarteter Fehler zeigt einen Dialog mit seinen Einzelheiten, und Sie können weiterarbeiten |
| `--on-error crash` | Ein unerwarteter Fehler beendet Navigator und gibt seine Einzelheiten aus |

In beiden Fällen wird der Fehler an `errors.log` neben der Datenbank angehängt: in `~/.local/state/navigator` oder
in dem Verzeichnis, das `--database` nennt. Die Seite [System](settings.md#system) der Einstellungen bietet dieselbe
Wahl.

## Innerhalb von Navigator

Wenn Sie `nav` auf der eigenen Befehlszeile von Navigator tippen, startet keine zweite Kopie: Es wird gemeldet,
dass Navigator bereits läuft und dass `Ctrl+O` zu ihm zurückführt.
