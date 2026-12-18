# Player

Das Plugin player spielt Musik im Hintergrund, während Sie arbeiten: Wählen Sie in einem Panel Lieder oder ganze Verzeichnisse aus und spielen Sie sie ab; ein kleines Fenster zeigt die Warteschlange. Es verwendet [mpv](https://mpv.io), das installiert sein muss (Paket `mpv`); ohne es sind die Befehle ausgegraut und sagen das.

## Abspielen

`Extras > Plugins > Playlist` oder das Kontextmenü (unter *Plugins*) einer Audiodatei oder eines Verzeichnisses:

| Befehl | Was er tut |
|---|---|
| *Auswahl abspielen* | Spielt die ausgewählten Dateien (oder die unter dem Cursor) sofort ab, anstelle dessen, was in der Warteschlange stand |
| *Zur Warteschlange hinzufügen* | Fügt sie hinter dem an, was in der Warteschlange steht; spielt sie ab, wenn nichts läuft |
| *Player zeigen* | Öffnet das Fenster der Warteschlange |
| *Stopp* | Hält die Wiedergabe an und leert die Warteschlange |

Ein Verzeichnis wird ganz abgespielt, mit allem, was darin ist. Wiedergabelisten (`.m3u`, `.pls`, `.cue`) werden als die Liste abgespielt, die sie sind.

## Das Player-Fenster

Das Fenster zeigt, was läuft, wie weit es ist, die Lautstärke und die Warteschlange (`▶` markiert das laufende Stück). Wird es geschlossen, läuft die Musik weiter; *Player zeigen* öffnet es wieder. Seine Tasten:

| Taste | Was sie tut |
|---|---|
| `Space` | Pause oder weiterspielen |
| `Enter` | Das Stück unter dem Cursor abspielen |
| `Ctrl+Right` / `Ctrl+Left` | Nächstes / vorheriges Stück |
| `Right` / `Left` | Vor- / zurückspulen (5 Sekunden) |
| `Gray +` / `Gray -` | Lauter / leiser |
| `Ins` | Die Auswahl des Panels zur Warteschlange hinzufügen |
| `Del` | Das Stück unter dem Cursor aus der Warteschlange entfernen |

Dieselben stehen im Menü *Player* des Fensters und lassen sich unter `Optionen > Konfiguration > Tastenbelegung` neu belegen.

## Wenn Navigator beendet wird

Die Musik hört auf. Ist `stop_on_exit` ausgeschaltet, spielt sie weiter, und der nächste Navigator übernimmt dieselbe Warteschlange.

## Einstellungen

In `navigator.ini`, unter `[plugin_player]`:

| Einstellung | Was sie tut |
|---|---|
| `enter_plays` | `Enter` auf einer Audiodatei spielt sie ab, anstatt zu tun, was `extensions.ini` sagt (anfangs aus) |
| `stop_on_exit` | Die Musik hört auf, wenn Navigator beendet wird (anfangs an) |
| `mpv_options` | Womit mpv gestartet wird (anfangs `--no-video`: nur Ton) |
| `seek_seconds` | Wie weit `Left` und `Right` spulen (5) |
