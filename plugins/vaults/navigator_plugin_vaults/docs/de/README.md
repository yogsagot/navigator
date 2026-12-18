# Tresore

Das Tresor-Plugin öffnet verschlüsselte Tresore in einem Panel: Sie geben das Passwort ein, und das Panel zeigt die
Dateien darin entschlüsselt an, sodass Sie mit ihnen wie in jedem Verzeichnis arbeiten können. Das Sperren des Tresors
schließt ihn wieder.

| Art | Was ein Tresor ist | Benötigt |
|---|---|---|
| gocryptfs | Ein Verzeichnis mit `gocryptfs.conf` | `gocryptfs` und FUSE |
| CryFS | Ein Verzeichnis mit `cryfs.config` | `cryfs` und FUSE |
| VeraCrypt | Eine Datenträgerdatei, `.hc` (oder TrueCrypts `.tc`) | `veracrypt` und die Berechtigung zum Einhängen (sie wird über sudo erfragt) |

Eine Art, deren Programm nicht installiert ist, sagt, was zu installieren ist.

## Öffnen

- `Enter` auf der `gocryptfs.conf` oder `cryfs.config` eines Tresors oder auf einem VeraCrypt-Datenträger.
- `Laufwerk > Plugins > Verschlüsselte Tresore > Tresor öffnen...`: der Tresor unter dem Cursor oder das
  Tresorverzeichnis, in dem das Panel steht.
- *Tresor öffnen...* im Kontextmenü eines Tresors (unter *Plugins*).

Das Passwort wird in einem Dialog abgefragt (erneut, wenn es falsch war) und dem Werkzeug vertraulich übergeben: Es
erscheint nie auf einer Befehlszeile, die andere Benutzer sehen könnten. Der Tresor wird in einem privaten Verzeichnis
von Navigator geöffnet, und das Panel wechselt dorthin. Geöffnete Tresore stehen in der Liste von `Alt+F1`/`Alt+F2`.

## Sperren

`Laufwerk > Plugins > Verschlüsselte Tresore > Tresor sperren` sperrt den Tresor, in dem das Panel steht (oder fragt,
welchen, wenn mehrere geöffnet sind), und *Alle sperren* sperrt jeden. Jedes Panel darin kehrt zuerst in das
Verzeichnis zurück, in dem der Tresor liegt, damit nichts ihn offen hält; ein Tresor, der noch einen Moment belegt ist,
wird erneut versucht.

Wenn Navigator beendet wird, werden die von ihm geöffneten Tresore gesperrt. Ein Tresor, den eine nicht regulär
beendete Sitzung offen gelassen hat, wird beim nächsten Start aufgeräumt.

## Einstellungen

In `navigator.ini`, unter `[plugin_vaults]`:

| Einstellung | Was sie tut |
|---|---|
| `enter_opens_vault` | `Enter` auf der Konfigurationsdatei oder dem Datenträger eines Tresors öffnet den Tresor (anfangs an); aus, öffnet `Enter` ihn wie jede Datei |
| `lock_on_exit` | Die geöffneten Tresore sperren, wenn Navigator beendet wird (anfangs an) |
