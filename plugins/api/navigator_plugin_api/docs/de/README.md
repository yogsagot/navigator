# API-Client

![Eine Anfrage im API-Client: Methode und URL, die Umgebung, die Seiten der Anfrage und das JSON, das zurückkam](shots/api-request.svg)

Der API-Client sendet HTTP-Anfragen und zeigt, was zurückkommt, wie Postman und Bruno es tun. Er speichert Anfragen
so wie Bruno: Eine **Sammlung** ist ein Ordner mit einer Datei `bruno.json`, und jede Anfrage ist darin eine
`.bru`-Textdatei, sodass sich eine Sammlung in einem Panel durchsehen, in git aufbewahren und auch in Bruno öffnen
lässt.

`Enter` auf einer `.bru`-Datei öffnet die Anfrage in ihrem Fenster. *Extras > Plugins > API-Client* enthält den Rest:

| Eintrag | Wirkung |
|---|---|
| *Neue Anfrage...* | Eine Anfrage im Verzeichnis des Panels, deren Name in einem Dialog erfragt wird. Ein Verzeichnis, das zu keiner Sammlung gehört, wird zu einer |
| *cURL importieren...* | Ein eingefügter `curl`-Befehl, als neue Anfrage geöffnet |
| *Postman importieren...* | Eine Postman-Sammlung (v2.1), als Sammlung in einem neuen Ordner im Verzeichnis des Panels angelegt |
| *OpenAPI importieren...* | Ein OpenAPI-3-Dokument (JSON oder YAML), als Sammlung angelegt: eine Anfrage je Operation, ein Ordner je Tag, eine Umgebung je Server |
| *Umgebungen...* | Die Umgebungen der Sammlung, in der das Panel steht |
| *Verlauf...* | Was gesendet wurde, das Neueste zuerst |

## Das Anfragefenster

Die oberste Zeile enthält die Methode, die URL und *Senden*; die Zeile darunter die **Umgebung**, aus der die
`{{variables}}` der Anfrage gefüllt werden. Darunter liegen die Seiten der Anfrage:

- *Parameter*: die Query. Sie folgt der URL, und die URL folgt ihr.
- *Header*: die eigenen Header der Anfrage. Die ihrer Ordner und der Sammlung (`folder.bru`, `collection.bru`)
  kommen beim Senden hinzu, wobei die der Anfrage selbst gewinnen.
- *Body*: seine Art -- keiner, JSON, Text, XML, ein URL-kodiertes Formular oder ein Multipart-Formular -- und sein
  Text im Editor oder seine Felder. Ein Multipart-Feld mit dem Wert `@file(path)` sendet diese Datei.
- *Auth*: keine, *inherit* (die des Ordners oder der Sammlung), Basic, Bearer, ein API-Schlüssel in einem Header
  oder in der Query, oder OAuth2-Client-Credentials, deren Token einmal geholt und bis zu seinem Ablauf behalten wird.
- *Variablen*: die eigenen Variablen der Anfrage.

Auf einer Seite mit Zeilen fügt `Ins` eine hinzu, `Enter` bearbeitet sie, `Del` löscht sie und `Space` schaltet sie
zwischen gesendet und behalten, aber nicht gesendet um, wie es die Schaltflächen neben der Liste tun.

Unter den Seiten steht, was zurückkam: der Status, die benötigte Zeit und die Größe, dann der Body -- JSON
eingerückt und eingefärbt, Markdown und HTML so dargestellt, wie `F3` sie zeigt -- und die Header. Eine Variable,
die nirgends gesetzt wird, steht neben der Umgebung und wird so gesendet, wie sie geschrieben ist.

| Taste | Wirkung |
|---|---|
| `Ctrl+Enter` | Die Anfrage senden. *Anfrage > Stopp* hält sie an |
| `F2` | Die Anfrage in ihrer `.bru`-Datei speichern. Eine nie gespeicherte Anfrage fragt nach einem Namen |
| `F3` | Der Body der Antwort in einem Betrachterfenster |
| `Shift+F3` | Ein JSON-Body als Datenbaum von `F3` |
| `Shift+F2` | Den Body der Antwort in einer Datei speichern |

*Anfrage > Als cURL kopieren* legt die Anfrage als `curl`-Befehl in die Zwischenablage, mit eingesetzten Variablen
und hinzugefügter Authentifizierung. Beim Speichern bleibt erhalten, was das Fenster nicht zeigt: Eine in Bruno
angelegte Sammlung behält ihre Skripte und Tests, die der API-Client nicht ausführt.

## Variablen und Umgebungen

`{{name}}` in der URL, einem Header, einem Feld oder dem Body wird beim Senden gefüllt, und zwar aus dem ersten
dieser Orte, der sie setzt: die eigenen Variablen der Anfrage, die ihrer Ordner (der nächste zuerst), die gewählte
Umgebung, dann die der Sammlung selbst. `{{process.env.NAME}}` liest die Datei `.env` neben `bruno.json`, dann
Navigators eigene Umgebung.

*Umgebungen...* listet die Umgebungen der Sammlung (`environments/NAME.bru`) und die Variablen jeder einzelnen auf.
Der Wert einer als *Geheim* markierten Variablen liegt im Schlüsselbund des Desktops, nie in der Datei: Die Datei
nennt nur ihren Namen, sodass sich eine Sammlung ohne ihre Passwörter und Token weitergeben lässt. Ohne
Schlüsselbund tragen Sie den Wert eines Geheimnisses unter demselben Namen in die Datei `.env` ein.

## Verlauf

Jede gesendete Anfrage wird mit dem aufbewahrt, was sie zurückbekam. *Verlauf...* listet sie auf; der Filter behält
die Zeilen, die das darin Getippte enthalten. `Enter` öffnet eine Anfrage so, wie sie gesendet wurde, ungespeichert
und mit ihrer Antwort; `F3` zeigt die Antwort; `Del` löscht den Eintrag. *Verlauf löschen* auf der Seite *Start* von
*Optionen > Einstellungen* leert ihn bei jedem Start, wie Navigators eigene Verläufe.

## In den Panels

Die Spalte *Methode*, angehakt in *Spalten einrichten*, zeigt die Methode jeder Anfrage neben ihrem Namen. Ein
Rechtsklick auf eine `.bru`-Datei bietet *Im API-Client öffnen* und *Als cURL kopieren* an, die Anfrage so, wie sie
geschrieben ist.

## Einstellungen

*Optionen > Einstellungen > API-Client* enthält das Zeitlimit, ob Weiterleitungen gefolgt und Zertifikate geprüft
werden, den größten gelesenen Body der Antwort, wie viele Anfragen der Verlauf behält und ob `Enter` auf einer
`.bru`-Datei sie hier öffnet. Das Plugin braucht `httpx`; ohne es wird nichts gesendet, und das Anfragefenster sagt,
was zu installieren ist.
