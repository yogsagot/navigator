# Kopieren und Einfügen in Navigator

Kopieren und Einfügen in einem Terminalprogramm ist weniger einfach, als es aussieht. Navigator besitzt kein eigenes
Fenster und kann daher nicht direkt mit der Zwischenablage Ihres Desktops sprechen, wie es ein grafischer Editor
kann. Es hat zwei Wege, sie zu erreichen:

- **Ein kleines Zwischenablage-Werkzeug**, das auf Ihrem Computer installiert ist (`xclip` oder `xsel` unter X11,
  `wl-clipboard` unter Wayland). Navigator übergibt den Text dem Werkzeug, und das Werkzeug legt ihn in die
  Zwischenablage. Das ist der zuverlässige Weg.
- **Ihr Terminal.** Navigator kann das Terminal bitten, Text in die Zwischenablage zu legen oder ihn von dort zu
  lesen. Manche Terminals tun das, manche fragen Sie zuerst, und manche übergehen die Anfrage ganz.

Hinzu kommt, dass Terminals manche Tasten für sich behalten; eine Taste, die in einem Terminal kopiert, erreicht
Navigator in einem anderen womöglich nie. Diese Anleitung erklärt, was wo funktioniert und wie Sie alles so
einrichten, dass es einfach funktioniert.

## Schnellstart

1. **Installieren Sie ein Zwischenablage-Werkzeug.** Finden Sie heraus, welche Art von Desktop-Sitzung Sie
   verwenden:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Installieren Sie dann das passende Werkzeug:

   | Sitzung   | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` funktioniert ebenso gut wie `xclip`; Sie brauchen nur eines davon.

2. **Verwenden Sie im Editor Ctrl+C, Ctrl+X und Ctrl+V.** Sie funktionieren in jedem bisher getesteten Terminal.

3. **Wenn Sie Ghostty verwenden**, fügen Sie diese Zeilen in `~/.config/ghostty/config` (oder `config.ghostty`) ein
   und starten Sie Ghostty neu:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Mehr brauchen die meisten nicht. Der Rest dieser Anleitung sind die Einzelheiten dahinter. Sie führen Navigator über
ssh auf einem Server aus? Siehe [Auf einem entfernten Server über ssh](#auf-einem-entfernten-server-über-ssh).

## Tasten

Die Tasten hängen davon ab, wo in Navigator Sie sich befinden.

### Im Editor (F4)

| Um                                         | Drücken Sie                         |
|--------------------------------------------|-------------------------------------|
| Kopieren                                   | **Ctrl+C**, Ctrl+Ins oder Ctrl+Alt+C |
| Ausschneiden                               | **Ctrl+X**, Shift+Del oder Ctrl+Alt+X |
| Einfügen                                   | **Ctrl+V**, Shift+Ins oder Ctrl+Alt+V |
| Den markierten Block löschen, ohne ihn zu kopieren | Ctrl+Del                    |

Alle vier stehen auch oben im Menü **Editor** (in der Menüleiste, solange ein Editor aktiv ist).

Kopieren und Ausschneiden wirken auf den markierten Block. Um einen Block zu markieren, halten Sie Shift gedrückt,
während Sie den Cursor bewegen, oder ziehen Sie mit der Maus.

Es gibt drei Tastensätze, weil kein einzelner Satz überall funktioniert:

- **Ctrl+Ins / Shift+Del / Shift+Ins** sind die ursprünglichen Tasten von DOS Navigator. Manche Terminals behalten
  Ctrl+Ins und Shift+Ins für sich (siehe [Hinweise zu Terminals](#hinweise-zu-terminals)).
- **Ctrl+C / Ctrl+X / Ctrl+V** sind die Tasten, die jedes andere Programm verwendet.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** sind ein Ersatzsatz, falls Ihr Terminal oder Desktop die anderen beiden
  beansprucht.

> **Sie kommen von DOS Navigator?** Dessen Editor verwendete Ctrl+C, Ctrl+X und Ctrl+V für Bild abwärts, Cursor
> abwärts und das Umschalten zwischen Einfügen und Überschreiben (WordStar-Tasten). Navigator verwendet sie
> stattdessen für die Zwischenablage. PgDn, Down und Ins erledigen diese Aufgaben weiterhin. Die übrigen
> WordStar-Tasten (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S und so weiter) sind standardmäßig ebenfalls nicht belegt; laden
> Sie `keybindings_wordstar.ini` über Optionen > Konfiguration > Tastenbelegung > Laden..., um sie zurückzubekommen,
> oder `keybindings_dn151.ini`, um zusätzlich DNs Ctrl+C/X/V zu erhalten.

### In Eingabezeilen von Dialogen und in der Befehlszeile

| Um            | Drücken Sie                                                                                        |
|---------------|----------------------------------------------------------------------------------------------------|
| Kopieren      | Ctrl+Ins: kopiert die Auswahl oder, wenn nichts ausgewählt ist, die ganze Zeile. Ctrl+C kopiert eine Auswahl. |
| Ausschneiden  | Shift+Del                                                                                          |
| Einfügen      | Shift+Ins oder Ctrl+V                                                                              |

Um Text in einer Zeile auszuwählen, halten Sie Shift gedrückt und bewegen den Cursor, oder ziehen Sie mit der Maus.

In der Befehlszeile unter den Panels **blättern Ctrl+E und Ctrl+X rückwärts und vorwärts durch den
Befehlsverlauf**, daher schneidet Ctrl+X dort nicht aus.

### In der Konsole (Ctrl+O)

Wählen Sie Text aus, indem Sie mit der Maus ziehen, oder doppelklicken Sie auf ein Wort. Dann:

| Um        | Drücken Sie                                                                         |
|-----------|-------------------------------------------------------------------------------------|
| Kopieren  | Ctrl+Ins, oder Ctrl+C, wenn kein Programm läuft                                     |
| Einfügen  | Die eigene Einfügetaste Ihres Terminals (meist Ctrl+Shift+V) oder ein Mittelklick   |

Läuft in der Konsole ein Programm, geht Ctrl+C wie erwartet an dieses Programm (meist, um es anzuhalten). Text, den
Sie einfügen, geht ebenfalls an das laufende Programm.

### Andere Wege zum Kopieren

- **Rechner**: die Schaltfläche *Kopieren* (Klassisch) und *Rechner > Kopieren* (in jeder Ansicht) legen das
  Ergebnis in die Zwischenablage.
- **Bildschirmausschnitt** (Alt+Shift+Ins): Verschieben und vergrößern Sie den Bereich mit den Pfeiltasten und
  Shift+Pfeiltasten und drücken Sie dann Enter, um diesen Teil des Bildschirms als Text zu kopieren -- oder ziehen
  Sie den Bereich mit der Maus auf; er wird kopiert, wenn Sie loslassen. Esc oder ein Rechtsklick verlässt ihn ohne
  zu kopieren.
- **Spaltensumme** (Alt+Ins im Editor, bei eingeschalteten vertikalen Blöcken): addiert die Zahlen in der
  markierten Spalte und legt die Summe in die Zwischenablage.

## Die Maus und die primäre Auswahl

Unter Linux gibt es eigentlich zwei Zwischenablagen:

- die **Zwischenablage**, gefüllt durch Kopieren und gelesen durch Einfügen;
- die **primäre Auswahl**, gefüllt schon durch das Auswählen von Text und eingefügt mit der mittleren Maustaste.

Navigator folgt derselben Konvention. Wenn Sie im Editor, in der Konsole oder in einer Eingabezeile über Text
ziehen, wird er zur primären Auswahl, und ein **Mittelklick** fügt die primäre Auswahl ein. Ein **Doppelklick**
wählt ein Wort aus.

Weil Navigator die Maus selbst nutzt, ist die eigene Mausauswahl Ihres Terminals nicht erreichbar, solange
Navigator läuft. Um sie trotzdem zu nutzen (um Text auf die Art des Terminals auszuwählen oder sein Kontextmenü zu
erreichen), **halten Sie Shift gedrückt**, während Sie ziehen oder klicken. Das funktioniert in den meisten
Terminals.

## Das Einfügen Ihres Terminals

Ihr Terminal hat eine eigene Einfügetaste, meist **Ctrl+Shift+V**, und einen Eintrag zum Einfügen in seinem Menü.
Dieses Einfügen erledigt das Terminal: Es tippt die Zwischenablage des Desktops in Navigator ein, als hätten Sie sie
getippt. Das funktioniert unabhängig von den Einstellungen von Navigator und davon, ob ein Zwischenablage-Werkzeug
installiert ist.

Deshalb kann das Einfügen von Text, der in einem anderen Programm kopiert wurde, gut funktionieren, während das
Kopieren *aus* Navigator heraus nicht klappt: Die erste Richtung ist Sache des Terminals, die zweite Sache von
Navigator.

## Die Einstellung „System-Zwischenablage“

**Optionen > Konfiguration > System-Einstellungen > System-Zwischenablage**

- **An** (Standard): Kopieren legt Text in die Zwischenablage Ihres Desktops, sodass andere Programme ihn einfügen
  können, und Einfügen liest die Zwischenablage des Desktops.
- **Aus**: Navigator führt eine eigene, private Zwischenablage, wie es DOS Navigator tat. Nichts, was Sie kopieren,
  verlässt Navigator. Das eigene Einfügen Ihres Terminals (Ctrl+Shift+V) bringt trotzdem herein, was die
  Zwischenablage des Desktops enthält.

Navigator behält immer eine eigene Kopie des zuletzt Kopierten, egal wie dies eingestellt ist.

## Hinweise zu Terminals

Manche Terminals behalten Tasten für sich, bevor Navigator sie überhaupt sieht, und sie unterscheiden sich darin, ob
sie einem Programm die Zwischenablage überlassen.

| Terminal                                  | Behält für sich                               | Lässt Navigator die Zwischenablage nutzen | Was zu tun ist                     |
|-------------------------------------------|-----------------------------------------------|-------------------------------------------|------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopieren: ja. Einfügen: fragt Sie zuerst  | Die Tasten freigeben (unten)       |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (nicht änderbar)          | Nein                                      | Ein Zwischenablage-Werkzeug installieren; Ctrl+C/X/V verwenden |
| **PyCharm und andere JetBrains-Terminals** | –                                            | Nein                                      | Ein Zwischenablage-Werkzeug installieren |

### Ghostty

Standardmäßig verwendet Ghostty **Ctrl+Ins**, um seine eigene Auswahl zu kopieren, und **Shift+Ins**, um die
primäre Auswahl einzufügen, sodass diese Tasten Navigator nie erreichen. Außerdem verwendet es Shift+PgUp,
Shift+PgDn, Shift+Home und Shift+End zum Blättern, die der Editor zum Markieren von Text braucht. Fügen Sie dies in
die Konfigurationsdatei von Ghostty ein und starten Sie Ghostty neu (schließen Sie jedes Fenster; ein neuer Reiter
genügt nicht):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

In Ghostty selbst können Sie weiterhin mit Ctrl+Shift+C und Ctrl+Shift+V kopieren und einfügen.

Ghostty fragt um Erlaubnis, bevor ein Programm die Zwischenablage *lesen* darf. Ist kein Zwischenablage-Werkzeug
installiert, wartet Navigator nicht auf Ihre Antwort und fügt stattdessen seine eigene letzte Kopie ein. Damit
Navigator die Zwischenablage ohne Nachfrage lesen darf, fügen Sie hinzu:

```
clipboard-read = allow
```

Welche Tasten Ghostty belegt, zeigt `ghostty +list-keybinds --default`.

### xfce4-terminal, GNOME Terminal, Tilix

Diese Terminals beruhen alle auf derselben Bibliothek (VTE), die **Ctrl+Ins** (Kopieren) und **Shift+Ins** (die
primäre Auswahl einfügen) selbst behandelt. Es gibt keine Einstellung, um diese Tasten freizugeben; verwenden Sie
daher stattdessen **Ctrl+C / Ctrl+X / Ctrl+V** (oder Ctrl+Alt+C / X / V).

Außerdem übergehen sie die Anfragen eines Programms, die Zwischenablage zu nutzen, daher ist **ein
Zwischenablage-Werkzeug nötig**, um aus Navigator heraus zu kopieren.

Öffnen Sie in **xfce4-terminal** außerdem *Edit > Preferences > Advanced* (in deutscher Oberfläche *Bearbeiten >
Einstellungen > Erweitert*) und schalten Sie **Disable all menu access keys** und **Disable menu shortcut key** ein.
Sonst öffnet das Terminal bei Alt+E, Alt+F, Alt+V, Alt+T, Alt+B, Alt+H und F10, die Navigator verwendet, seine
eigenen Menüs. Mit der Zwischenablage hat das nichts zu tun, aber es ist das Nächste, worauf Sie stoßen würden.

### PyCharm und andere JetBrains-IDEs

Das eingebaute Terminal übergeht die Anfragen eines Programms, die Zwischenablage zu nutzen; installieren Sie daher
ein Zwischenablage-Werkzeug. Ist *System-Zwischenablage* aus, funktioniert Kopieren und Einfügen innerhalb von
Navigator auch ohne.

## Ohne Zwischenablage-Werkzeug

Navigator funktioniert auch ohne installiertes Zwischenablage-Werkzeug:

- Kopieren und Einfügen **innerhalb von Navigator** funktionieren. Wenn die Zwischenablage des Desktops nicht
  gelesen werden kann, fügt Navigator seine eigene letzte Kopie ein. Beim ersten Mal schlägt eine Meldung vor, ein
  Zwischenablage-Werkzeug zu installieren.
- Kopieren **aus Navigator** in andere Programme funktioniert nur, wenn Ihr Terminal die Anfrage annimmt (Ghostty
  tut es; xfce4-terminal, GNOME Terminal und PyCharm nicht).
- Einfügen **in Navigator** aus anderen Programmen funktioniert immer mit der eigenen Einfügetaste Ihres Terminals
  (Ctrl+Shift+V).

Der Haken ist, dass das Einfügen von Navigator dann womöglich einfügt, was *Sie zuletzt in Navigator kopiert
haben*, und nicht, was Sie seither in einem anderen Programm kopiert haben.

## Auf einem entfernten Server über ssh

Wenn Sie Navigator über ssh auf einem anderen Rechner ausführen, läuft Navigator *dort*, die gewünschte
Zwischenablage ist aber auf *Ihrem* Computer. Ein Zwischenablage-Werkzeug auf dem Server hilft allein nicht: Der
Server hat keinen Desktop, also kann `xclip` dort den Text nirgendwo ablegen. Es gibt drei Wege, die Lücke zu
überbrücken, und Sie können mehr als einen nutzen.

**Kopieren und Einfügen innerhalb von Navigator funktioniert immer**, was auch immer Sie einrichten. Ist die
Zwischenablage auf Ihrem Computer nicht erreichbar, fügt Navigator seine eigene letzte Kopie ein.

### Hereinholen: die Einfügetaste Ihres Terminals

Das eigene Einfügen Ihres Terminals (meist **Ctrl+Shift+V** oder sein Menü) tippt Ihre lokale Zwischenablage in die
ssh-Sitzung. Es braucht keine Einrichtung und ist der schnellste Weg, Text von Ihrem Computer hereinzuholen, weil
nichts zurückreisen muss, um ihn abzuholen. Die eigenen Einfügetasten von Navigator brauchen Sie nur für Text, den
Sie innerhalb von Navigator kopiert haben.

### Hinauskopieren: Ihr Terminal (OSC 52)

Navigator bittet Ihr lokales Terminal, kopierten Text in Ihre Zwischenablage zu legen, mit einer Terminalfunktion
namens OSC 52. Die Anfrage reist wie jede andere Ausgabe die ssh-Verbindung entlang und braucht daher nichts auf dem
Server. Ob sie funktioniert, hängt von Ihrem **lokalen** Terminal ab:

| Terminal                                  | Hinauskopieren                                   |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Funktioniert                                     |
| kitty                                     | Funktioniert (`clipboard_control` muss `write-clipboard` erlauben, was es standardmäßig tut) |
| Alacritty                                 | Funktioniert (`osc52` in `[terminal]` darf nicht `Disabled` sein) |
| xfce4-terminal, GNOME Terminal, Tilix     | Nicht unterstützt; verwenden Sie X11-Weiterleitung (unten) |
| PyCharm und andere JetBrains-Terminals    | Nicht unterstützt                                |

Um Ihr Terminal ohne Navigator zu testen, führen Sie dies auf dem Server aus und fügen dann auf Ihrem Computer ein:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

Kommt `hello` an, funktioniert auch das Kopieren aus Navigator heraus. Wenn nicht, übergeht Ihr Terminal OSC 52.

OSC 52 kann die Zwischenablage auch *lesen*, aber die meisten Terminals verweigern das oder fragen Sie zuerst;
verwenden Sie zum Hereinholen daher die Einfügetaste des Terminals.

### Beide Richtungen: X11-Weiterleitung

ssh kann X11-Verbindungen vom Server zurück zu Ihrem Computer tragen. Der Server erhält dann ein `DISPLAY`, das zu
Ihrem Desktop führt, und das Zwischenablage-Werkzeug von Navigator auf dem Server erreicht **Ihre** Zwischenablage,
zum Kopieren wie zum Einfügen, egal was Ihr Terminal unterstützt.

Sie brauchen:

- **Auf Ihrem Computer**: einen X-Server. Jeder X11-Desktop hat einen; unter Wayland erledigt das XWayland und teilt
  die Zwischenablage mit Wayland-Programmen.
- **Auf dem Server**: `xclip` (oder `xsel`) und `xauth` (`sudo apt install xclip xauth` oder `sudo dnf install xclip
  xorg-x11-xauth`) sowie `X11Forwarding yes` in `/etc/ssh/sshd_config`, was die meisten Distributionen bereits
  setzen. Prüfen Sie das mit `sudo sshd -T | grep -i x11forwarding`.

Verbinden Sie sich dann mit **`-Y`**:

```sh
ssh -Y user@server
```

Beim ersten Mal sehen Sie vielleicht `/usr/bin/xauth: file /home/user/.Xauthority does not exist`. Das ist harmlos:
`xauth` legt die Datei an, und die Meldung kommt nicht wieder. Um zu prüfen, dass es funktioniert:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Starten Sie Navigator aus derselben Sitzung, mit eingeschalteter *System-Zwischenablage*. Um X11 bei jeder
Verbindung zu diesem Server weiterzuleiten, fügen Sie dies auf Ihrem Computer in `~/.ssh/config` ein:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Gut zu wissen:

- **Sicherheit.** `-Y` vertraut dem Server Ihre X-Sitzung an: Ein Programm dort, oder jeder mit root-Rechten dort,
  kann Ihre Tastenanschläge, Ihren Bildschirm und Ihre Zwischenablage lesen, solange Sie verbunden sind. Verwenden Sie
  es nur mit Servern, denen Sie vertrauen. Das einfache `-X` schränkt den Server ein, aber die Einschränkung kann
  auch `xclip` am Lesen Ihrer Zwischenablage hindern, sodass das Einfügen womöglich nicht funktioniert.
- **Einfügen hat eine kurze Verzögerung.** Jedes Einfügen in Navigator startet `xclip` auf dem Server, das Ihre
  Zwischenablage über das Netzwerk holt. Ein paar hundert Millisekunden sind über das Internet normal. Die
  Einfügetaste Ihres Terminals vermeidet den Hin- und Rückweg. Dauert das Holen länger als 2 Sekunden, gibt Navigator
  auf und fügt seine eigene letzte Kopie ein.
- **Eine Kopie kann beim Trennen verschwinden.** `xclip` stellt kopierten Text weiterhin vom Server aus bereit; fügen
  Sie ihn daher vor dem Abmelden irgendwo auf Ihrem Computer ein, wenn Sie ihn danach noch brauchen.

### In tmux oder screen

Lassen Sie **tmux** die OSC-52-Kopieranfragen an Ihr Terminal weiterreichen, indem Sie dies in `~/.tmux.conf`
einfügen:

```
set -g set-clipboard on
```

X11-Weiterleitung funktioniert in tmux, solange die tmux-Sitzung aus einer ssh-Sitzung mit Weiterleitung gestartet
wurde. Eine früher angelegte oder aus einer neuen Verbindung wieder angehängte Sitzung behält das alte `DISPLAY`.
Führen Sie dort `export DISPLAY=...` mit dem neuen Wert aus, oder starten Sie Navigator in einem neuen tmux-Fenster.

Gibt ein Terminal beim Kopieren Zeichensalat aus, können Sie den Weg über das Terminal abschalten, indem Sie
Navigator mit `NAVKIT_CLIPBOARD=off nav` starten.

## Fehlerbehebung

**Kopieren tut nichts, oder der Text kommt in anderen Programmen nicht an.**
Es ist kein Zwischenablage-Werkzeug installiert, und Ihr Terminal übergeht die Anfrage von Navigator. Installieren
Sie `xclip` oder `wl-clipboard` (siehe [Schnellstart](#schnellstart)).

**Einfügen fügt alten Text ein, nicht das, was ich gerade in einem anderen Programm kopiert habe.**
Navigator konnte die Zwischenablage des Desktops nicht lesen und hat seine eigene letzte Kopie verwendet.
Installieren Sie ein Zwischenablage-Werkzeug. In Ghostty können Sie auch `clipboard-read = allow` setzen. Bis dahin
verwenden Sie die Einfügetaste Ihres Terminals (Ctrl+Shift+V).

**Shift+Ins fügt etwas anderes ein als Ctrl+V.**
Ihr Terminal hat Shift+Ins abgefangen und statt der Zwischenablage die *primäre Auswahl* (den zuletzt irgendwo
markierten Text) eingefügt. Geben Sie die Taste in Ghostty wie oben gezeigt frei. In xfce4-terminal und GNOME
Terminal verwenden Sie Ctrl+V.

**Eine Taste tut überhaupt nichts.**
Wahrscheinlich behält Ihr Terminal oder Desktop diese Taste. Aus einem Quellcode-Checkout von Navigator können Sie
sehen, was tatsächlich ankommt:

```sh
./venv/bin/python tools/keyprobe.py
```

Drücken Sie die Taste. Wird nichts ausgegeben, hat das Terminal sie behalten. Drücken Sie zweimal `q`, um zu beenden.
Verwenden Sie eine andere der oben genannten Tasten, oder belegen Sie eine eigene (nächster Abschnitt).

**Über ssh kommt kopierter Text nie auf meinem Computer an.**
Der Server hat keinen Desktop, und Ihr lokales Terminal übergeht OSC 52. Verwenden Sie X11-Weiterleitung
(`ssh -Y`) oder ein Terminal, das OSC 52 unterstützt; siehe
[Auf einem entfernten Server über ssh](#auf-einem-entfernten-server-über-ssh).

**Über ssh dauert das Einfügen einen Moment.**
Mit X11-Weiterleitung holt jedes Einfügen Ihre Zwischenablage über das Netzwerk. Verwenden Sie für Text von Ihrem
Computer die Einfügetaste Ihres Terminals (Ctrl+Shift+V); sie braucht den Hin- und Rückweg nicht.

**In einem Terminal funktioniert es, in einem anderen nicht.**
Das ist zu erwarten. Sehen Sie dieses Terminal in den [Hinweisen zu Terminals](#hinweise-zu-terminals) nach.

## Die Tasten ändern

Jede Taste können Sie in **Optionen > Konfiguration > Tastenbelegung** ändern, oder in
`~/.config/navigator/keybindings.ini`. Ein Befehl kann mehrere Tasten haben, durch Kommas getrennt:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Eine Taste kann an derselben Stelle nur zu einem Befehl gehören. Um Ctrl+C im Editor etwas anderem zu geben, nehmen
Sie sie zuerst `clipboard_copy` weg.

Navigator schreibt die Datei beim ersten Start mit allen Standardwerten und behält, was darin steht. Ist Ihre Datei
älter als eine Änderung der Standardwerte, behält sie Ihre alten Tasten. Wählen Sie den Befehl im Dialog
Tastenbelegung und drücken Sie **Standard**, um die neuen zu übernehmen.
