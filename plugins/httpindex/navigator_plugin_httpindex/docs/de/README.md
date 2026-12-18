# HTTP-Verzeichnisse

Das Plugin HTTP-Verzeichnisse öffnet die Verzeichnisliste eines Webservers in einem Panel: die Seiten, die Apache,
nginx, lighttpd, Caddy oder `python -m http.server` aus einem Verzeichnis machen, etwa der Spiegel einer Distribution,
die Downloads eines Build-Servers oder der freigegebene Ordner eines Kollegen. Ihre Dateien werden wie die eines
Verzeichnisses aufgelistet. `F3` betrachtet eine, `F5` kopiert Dateien heraus ins andere Panel, und `Enter` geht in ein
Verzeichnis hinein.

## Eines öffnen

- `Extras > Verbindung > HTTP-Verzeichnis...` oder *HTTP-Verzeichnis...* unter *Verbindung* in der Liste von
  `Alt+F1`/`Alt+F2`: Geben Sie die Adresse ein, etwa `https://mirror.example.org/pub/`.
- Beim Start auf der Befehlszeile: `nav https://mirror.example.org/pub/`.

`Alt+H` (Trennen) schließt es, wie jede Verbindung.

## Was angezeigt wird

Die Namen stammen aus den Links der Seite: Jeder Link auf etwas in diesem Verzeichnis ist ein Eintrag, und einer, der
auf `/` endet, ist ein Verzeichnis. Links anderswohin, die Sortierlinks der Seite und ihr übergeordnetes Verzeichnis
werden weggelassen. Zeit und Größe sind das, was die Seite anzeigt. Viele Server runden die Größe (`12K`), daher
können die Größen im Panel ungefähr sein; beim Betrachten oder Kopieren gilt die genaue Größe des Servers.

`F3` liest eine große Datei stückweise, wenn der Server es erlaubt, sodass sich eine große Datei sofort öffnet.
Andernfalls wird die Datei zuerst ganz geholt. Nichts kann geschrieben werden: Kopieren in das Panel, Löschen,
Umbenennen und Anlegen von Verzeichnissen sind ausgegraut.

## Passwörter

Ein Server, der nach einem Passwort fragt, braucht einen Benutzernamen in der Adresse:
`https://ann@files.example.org/private/`. Navigator fragt dann nach dem Passwort, und *Im Schlüsselbund speichern*
bewahrt es im Schlüsselbund des Desktops auf. Es wird nur an diesen Server gesendet und nicht dorthin weitergegeben,
wohin der Server umleitet.

Verwenden Sie für alles, was ein Passwort braucht, lieber `https://`-Adressen: Über `http://` reist das Passwort
unverschlüsselt.
