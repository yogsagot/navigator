# Plugins

Ein Plugin ist Code, den jemand anderes als die Autoren von Navigator geschrieben hat und den Navigator beim Start
lädt. Ein Plugin kann Befehle, Menüeinträge, Fenster, Einstellungen, Panelspalten, Verbindungen und Archivformate
hinzufügen oder einen Vorgang verweigern (ein Plugin kann zum Beispiel verhindern, dass bestimmte Dateien gelöscht
werden). Plugins sind nicht Teil von DOS Navigator, der keine hatte.

**Ein Plugin läuft mit Ihren Rechten**: Es kann alles lesen und ändern, was Sie lesen und ändern können. Installieren
Sie Plugins aus dem Katalog, dessen Plugins jemand gelesen hat, oder von Leuten, denen Sie vertrauen.

Jede Änderung an den Plugins wird wirksam, wenn Navigator das nächste Mal startet. Navigator lädt oder entlädt nie ein
Plugin, während er läuft.

## Wo Plugins die Menüs ergänzen

Plugins machen Navigators Menüs nicht länger. Ein Spiel steht unter `≡ > Spiele`, das an die Stelle von *Spiel* tritt,
sobald ein Spiel-Plugin installiert ist, mit Navigators eigenem Spiel an erster Stelle. Was ein Plugin einem anderen
Menü hinzufügt, steht im Untermenü *Plugins* dieses Menüs (`Extras > Plugins`, `Laufwerk > Plugins`), so wie das, was
es einem Rechtsklick-Menü hinzufügt, im Untermenü *Plugins* jenes Menüs steht. Jedes davon erscheint nur, wenn ein
Plugin etwas hineingelegt hat.

Eine Funktion, die zu Navigator gehörte, bevor sie eines von [Navigators eigenen Plugins](#navigators-eigene-plugins) wurde, behält ihren
alten Platz: *Datei > Projekte*, *Datei > Kodierung > Verschlüsselung*, *Editor > Optionen > Geteilte Vorschau*, *Editor > Sprachserver*, *Laufwerk > Verzeichnisgrößen* und die
Einträge von *Extras > Verbindung* und *Extras > Remote-Shell*.

## Navigators eigene Plugins

Auch diese Plugins schreiben die Autoren von Navigator, aber sie gehören nicht zu Navigators Paketen: Installieren Sie
eines aus [dem Katalog](#der-katalog) oder mit `nav plugin install ID`. Nach der Installation steht sein Handbuch unter
*Plugins* am Ende des Inhaltsverzeichnisses der Hilfe.

| Plugin | Was es hinzufügt |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP- und FTPS-Server, Windows- und Samba-Freigaben, Amazon S3 und kompatiblen Speicher und jedes Remote, das rclone kennt |
| `containers`, `k8s` | Docker- und Podman-Container, Android-Geräte über adb, Kubernetes-Pods |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument und andere, von `F3` als Seite gezeigt |
| `encryption` | *Datei > Kodierung > Verschlüsselung*, mit GnuPG oder age |
| `dirsizes` | *Laufwerk > Verzeichnisgrößen*: was unter einem Verzeichnis den Platz belegt |
| `preview` | *Editor > Optionen > Geteilte Vorschau*: Einen Markdown- oder HTML-Text neben sich selbst aufbereitet zeigen |
| `lsp` | *Editor > Sprachserver*: Den Text beim Sprachserver öffnen, den lsp.ini dafür nennt |
| `api` | *Extras > Plugins > API-Client*: HTTP-Anfragen, gesendet und gespeichert wie in Bruno, mit Umgebungen und Verlauf; Postman, OpenAPI und cURL importiert |
| `irc` | *Extras > Plugins > IRC-Client*: IRC so, wie mIRC es spricht, ein Reiter für jeden Kanal und jede Query, mit Logs und DCC-Dateiübertragungen |
| `projects` | *Datei > Projekte*: der Baum eines Ordners neben dem Editor, seine Dateien in Registerkarten |
| `processes`, `services` | Die Prozessliste und der Systemmonitor; die Dienste des Systems |
| `git`, `vcs` | Log, Commits und Zweige von git; Statusbuchstaben für git, Mercurial, Subversion und Jujutsu |

Der Katalog führt die übrigen: Sicherungen, Snapshots, Tresore, Schlagwörter, Fotos, Musik, PDF-Werkzeuge, einen
Musikspieler, Cron-Jobs, eine Webfreigabe, einen Assistenten und Spiele.

## Das Feld Plugins

`Optionen > Plugins` listet jedes Plugin mit seiner Version und seinem Zustand:

| Zustand | Was er bedeutet |
|---|---|
| Laufend | Geladen und in Betrieb |
| Aus | Deaktiviert; Navigator lädt es nicht |
| Fehlgeschlagen | Es hat beim Laden oder Starten einen Fehler ausgelöst und wurde ausgelassen. Die Zeilen unter der Liste sagen zuerst, warum; [`Warum`](#wenn-ein-plugin-fehlschlägt) zeigt den ganzen Bericht |
| Für anderen Navigator | Es wurde für eine andere Version von Navigator oder seiner Plugin-Schnittstelle geschrieben und wird nicht geladen |
| Nach Neustart an, Nach Neustart aus, Nach Neustart entfernt, *Version* nach Neustart | Eine Änderung, die darauf wartet, dass Navigator wieder startet |

Die Zeilen unter der Liste betreffen das Plugin am Cursor: warum es fehlgeschlagen ist oder ausgelassen wird, falls
das so ist, dann seine Beschreibung, seine Kategorie und Schlagwörter, dann seine Herkunft: von Navigator installiert,
mit pip installiert oder ein Verzeichnis in `plugins/` neben `navigator.ini`.

| Schaltfläche | Was sie tut |
|---|---|
| Aktivieren, Deaktivieren | Schaltet das Plugin ab dem nächsten Start ein oder aus. Das wird in `navigator.ini` unter `[plugins]` vermerkt |
| Entfernen | Entfernt ein Plugin, das Navigator installiert hat, und fragt, ob auch seine Einstellungen, seine Tabellen in der Datenbank und seine Dateien entfernt werden sollen. Ein mit pip installiertes Plugin wird mit pip entfernt, eines in `plugins/` durch Löschen seines Verzeichnisses |
| Hinzufügen | Installiert ein Plugin aus einer Datei oder von einer Adresse (siehe unten) |
| Katalog | Öffnet [den Katalog](#der-katalog) |
| Optionen | Öffnet die Seite des Plugins unter `Optionen > Einstellungen`, bei einem laufenden Plugin, das eine hat |
| Warum | Bei einem Plugin, das fehlgeschlagen ist oder ausgelassen wird: [warum](#wenn-ein-plugin-fehlschlägt), vollständig |
| Neustart | Startet Navigator neu und behält die Fenster auf dem Desktop, damit die Änderungen wirksam werden. Nach ungespeicherten Texten und Arbeit im Hintergrund fragt es wie beim Beenden |
| Schließen | Schließt das Feld. Was die Schaltflächen getan haben, bleibt bestehen |

## Wenn ein Plugin fehlschlägt

`Warum` öffnet ein Feld mit dem Grund, aus dem das Plugin fehlgeschlagen ist, und darunter den Bericht, den Navigator
in `errors.log` (neben seiner Datenbank) geschrieben hat, als das Plugin beim Importieren, Registrieren oder Starten
einen Fehler ausgelöst hat: den Fehler und die Codezeilen, aus denen er kam, die letzte Zeile ist der Fehler selbst.
`Kopieren` legt den Grund und den Bericht in die Zwischenablage, um sie an den Betreuer des Plugins zu schicken. Ein
Plugin, das ausgelassen wurde, bevor irgendein Code von ihm lief (seine `plugin.toml` ließ sich nicht lesen, oder es
ist für einen anderen Navigator), hat keinen Bericht: Der Grund ist alles, was es gibt.

Häufige Gründe:

| Grund | Was zu tun ist |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Das Plugin braucht eine Bibliothek, die nicht installiert ist. Installieren Sie es erneut aus dem Katalog, der installiert, was es braucht, oder installieren Sie die Bibliothek |
| `... is not an installed package` | Ein Einstiegspunkt nennt ein Paket, das Python nicht finden kann: ein mit pip nicht vollständig entferntes Plugin. Installieren Sie es mit pip erneut oder entfernen Sie es |
| `... has the id` | Zwei Plugins haben dieselbe ID; das zuerst gefundene wird geladen, das andere ausgelassen |

## Der Katalog

`Katalog` liest den Plugin-Index, die Liste der Plugins, die die Betreuer von Navigator gelesen haben, und zeigt sie in
einem Raster, so groß wie der Bildschirm es zulässt. Tippen Sie in `Suchen` (oder einfach im Raster), um die Plugins zu
behalten, die jedes getippte Wort in Name, Beschreibung oder Schlagwörtern haben. `Kategorie` behält die einer Art:
Dateien und Laufwerke, Betrachter und Dokumente, Entwicklung, System, Multimedia, Produktivität, KI, Spiele oder alle.
Jede Zeile zeigt:

| Spalte | Was sie zeigt |
|---|---|
| Status | *Installiert*, *Aktualisierung* (eine neuere Version als Ihre ist erschienen), *Nicht verfügbar* (keine Version passt zu diesem Navigator, Python oder Rechner) oder nichts: nicht installiert |
| Plugin, Name | Die ID des Plugins und sein Name |
| Kategorie | Welche Art Plugin es ist (auf einem Bildschirm, der breit genug ist; sonst wird es unter dem Raster gezeigt) |
| Neueste | Seine neueste Version, die zu diesem Navigator, Python und Rechner passt |
| Installiert | Die Version, die Sie haben, falls vorhanden |
| Beschreibung | Was es tut (auf einem Bildschirm, der breit genug ist; sonst wird es unter dem Raster gezeigt) |

Installierte Plugins werden in der Hervorhebungsfarbe der Liste gezeichnet, Aktualisierungen fett und nicht verfügbare
blass. Ein Klick auf den Titel einer Spalte sortiert nach ihr, ein zweiter kehrt die Reihenfolge um. Die Zeile über
dem Raster zählt die gelisteten Plugins, wie viele installiert sind und wie viele eine Aktualisierung haben. Unter dem
Raster stehen die Beschreibung des Plugins am Cursor, seine Kategorie und Schlagwörter und was davon installiert ist.

Die Schaltfläche daneben sagt, was sie tun wird: `Installieren` installiert die neueste passende Version,
`Aktualisieren` ersetzt Ihre Version durch sie, und sie lautet `Installiert` (und tut nichts), wenn Sie die neueste
haben. Ein Doppelklick auf eine Zeile oder Enter darauf tut dasselbe. Der Katalog bleibt offen, und seine Zeile wird
zu *Installiert*, sodass Sie zum nächsten Plugin weitergehen können. `Alle aktualisieren` oben aktualisiert jedes
Plugin, das eine Aktualisierung hat, eines nach dem anderen unter einem Fortschrittsbalken; `Abbrechen` hält an,
sobald das gerade installierte Plugin fertig ist, und ein Plugin, das fehlschlägt, wird am Ende genannt, während die
übrigen trotzdem aktualisiert werden. Was installiert ist, läuft ab dem nächsten Start von Navigator: Das Schließen
des Katalogs führt zurück zum Feld Plugins, wo `Neustart` das erledigt.

Jedes Plugin und jede Bibliothek, die es braucht, wird heruntergeladen und gegen die Prüfsumme geprüft, die der Index
angibt; eine abweichende Datei wird abgelehnt. Der Index ist signiert, und Navigator prüft die Signatur, wenn `gpg`
installiert ist. Wenn die Zeile unten im Katalog sagt, dass der Index nicht verifiziert ist, konnte Navigator ihn
nicht prüfen und verlässt sich auf die sichere Verbindung und die Prüfsummen.

## Aus einer Datei installieren

`Hinzufügen` fragt nach dem Wheel eines Plugins (einer `.whl`-Datei), einem `.zip` seines Pakets oder einer
`https://`-Adresse von einem der beiden. Ein so installiertes Plugin hat niemand geprüft, daher fragt Navigator vor
der Installation nach.

## Von der Befehlszeile

Der Befehl `nav plugin` tut dasselbe, ohne Navigator zu öffnen:

```
nav plugin list                    jedes Plugin und sein Zustand
nav plugin search WORDS            die Plugins des Katalogs mit diesen Wörtern (--category ID: einer Art)
nav plugin install NAME            ein Plugin aus dem Katalog (NAME==VERSION für eine bestimmte Version)
nav plugin install FILE.whl        ein Plugin aus einer Datei oder von einer https://-Adresse, nach Rückfrage
nav plugin update                  neuere Versionen dessen, was der Katalog installiert hat
nav plugin disable NAME            und enable
nav plugin remove NAME             --purge entfernt auch seine Einstellungen, Tabellen und Dateien
nav plugin info NAME               was das Plugin über sich sagt und wo es liegt
```

`nav --no-plugins` startet Navigator ohne jedes Plugin, was hilft, wenn ein Plugin Navigator am Funktionieren hindert.

## Wo Plugins aufbewahrt werden

Navigator bewahrt die Plugins, die er installiert, in `~/.local/share/navigator/plugins/` auf (unter `$XDG_DATA_HOME`,
wenn das gesetzt ist), und die eigenen Dateien eines Plugins in `~/.local/share/navigator/plugin-data/`. Navigator
lädt kein Plugin aus einem Verzeichnis, das ein anderer Benutzer ändern kann. Die Hilfeseiten eines Plugins stehen auf
der Inhaltsseite dieser Hilfe unter *Plugins*.
