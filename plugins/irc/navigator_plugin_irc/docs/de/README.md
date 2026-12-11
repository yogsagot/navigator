# IRC-Client

![Das Fenster eines IRC-Netzwerks: ein Reiter für seinen Status, einer für jeden Kanal und jede Query, die Zeilen eines Kanals mit seinen Mitgliedern daneben und die Eingabezeile](shots/irc-channel.svg)

Der IRC-Client spricht IRC so, wie mIRC es tut: ein Fenster für jedes Netzwerk, mit einem Reiter für den Status des
Netzwerks und einem für jeden Kanal und jedes private Gespräch (eine *Query*). Die Mitglieder eines Kanals stehen
neben seinen Zeilen, und was in die Zeile unten getippt wird, wird im gezeigten Reiter gesagt oder ausgeführt, wenn es
ein `/command` ist. *Extras > Plugins > IRC-Client* enthält:

| Eintrag | Wirkung |
|---|---|
| *Verbinden...* | Ein gespeichertes Netzwerk oder ein eingetippter Server (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) mit dem Nick, der genommen wird |
| *Netzwerke...* | Die gespeicherten Netzwerke: ihre Server, Nicks, Passwörter und die Kanäle, die sie betreten |
| *Übertragungen* | Die per DCC empfangenen und gesendeten Dateien, wie weit jede ist oder wie sie endete |

Ein bereits geöffnetes Netzwerk wird nach vorn geholt, statt noch einmal geöffnet zu werden. Ein ohne Port
eingetippter Server wird mit TLS auf 6697 erreicht; `+` vor einem Port verlangt TLS darauf, und 6697 und 7000 haben
es immer.

## Das IRC-Fenster

Die Reiter stehen in der obersten Zeile: zuerst der Status des Netzwerks, dann die Kanäle und Queries in der
Reihenfolge, in der sie geöffnet wurden. Ein Reiter mit etwas Neuem darin ist markiert; ein Kanal, in dem der Client
nicht mehr ist, steht in Klammern. Die Zeile unter den Reitern ist das Thema des Kanals, im Status der Server und
seine Verzögerung (Lag).

| Taste | Was sie tut |
|---|---|
| `Enter` | Das Getippte sagen oder das `/command` ausführen |
| `Up`, `Down` | Was in diesem Reiter vorher getippt wurde |
| `Tab` | Das Wort vor dem Cursor vervollständigen: einen Nick (wer zuletzt sprach, zuerst; am Zeilenanfang gefolgt von `: `), einen `#channel` oder ein `/command`. Noch einmal `Tab` bietet den nächsten an |
| `PgUp`, `PgDn` | Die Zeilen blättern; hochgeblättert wird, was ankommt, unten rechts gezählt |
| `Ctrl+End` | Zurück zur neuesten Zeile |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Der nächste Reiter, der vorige |
| `Alt+1`...`Alt+9` | Der Reiter mit dieser Nummer |
| `Ctrl+W` | Den Reiter schließen: ein Kanal wird verlassen, eine Query vergessen; im Status wird das Fenster geschlossen |

Jeder Reiter behält, was in ihm halb getippt wurde. Das Menü *IRC* des Fensters enthält *Betreten...*, *Query
öffnen...*, *Nick...*, *Abwesend*, *Kanalliste*, die Reiter, *Query mit Nick* und *Whois zu Nick* für den Nick unter
dem Cursor der Liste, *Neu verbinden*, *Trennen* und *Schließen*; `Enter` auf einem Nick in der Liste öffnet eine
Query mit ihm. Ein verbundenes Fenster zu schließen fragt zuerst nach und verlässt dann das Netzwerk mit der
Quit-Nachricht.

Eine Zeile, die nicht mit `/` beginnt, wird im Reiter gesagt. Diese Befehle sind die des Clients selbst; jeder andere
wird so, wie er getippt ist, an den Server geschickt (`/knock #channel` wird zu `KNOCK #channel`), und `//text` sagt
den Text samt Schrägstrich.

| Befehl | Wirkung |
|---|---|
| `/join #channel [key]` | Einen Kanal betreten (`#` darf fehlen); mehrere mit Kommas |
| `/part [#channel] [reason]` | Den Kanal verlassen |
| `/msg nick text`, `/query nick [text]` | Etwas privat sagen; `/query` öffnet seinen Reiter |
| `/me text` | Eine Aktion: *\* me winkt* |
| `/notice target text`, `/ctcp nick command` | Eine Notice, eine CTCP-Anfrage (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Den Nick ändern |
| `/topic [text]` | Das Thema des Kanals zeigen oder setzen |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Hinauswerfen, bannen (aus einem Nick wird `nick!*@*`), beides |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | `@` und `+` geben oder nehmen |
| `/mode [target] modes`, `/invite nick [#channel]` | Modi; eine Einladung |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Wer jemand ist; wer in einem Kanal ist; die Kanäle des Servers |
| `/away [text]`, `/back` | Abwesend mit einer Nachricht, und zurück |
| `/dcc send nick [file]`, `/dcc chat nick` | Eine Datei senden, einen Chat anbieten (siehe *DCC* unten) |
| `/clear`, `/close` | Den Reiter leeren (hier, nicht sein Log); ihn schließen |
| `/quit [reason]` | Das Netzwerk verlassen; das Fenster bleibt |
| `/raw line` | Eine Zeile so, wie sie ist, an den Server senden |

Fettschrift und Farben, die andere senden, werden so gezeigt, wie mIRC sie zeigt (die Einstellung *mIRC-Farben
zeigen* schaltet sie ab). Um sie zu senden, tippen Sie `%B` für fett, `%C` und eine Farbnummer für Farbe (`%C4red`),
`%I` kursiv, `%U` unterstrichen, `%R` invers, `%O`, um alle zu beenden, und `%%` für ein Prozentzeichen: `Ctrl+B` und
`Ctrl+K` sind Tasten von Navigator selbst.

Eine Zeile, die den Nick oder eines der *Hervorhebungswörter* nennt, ist eine Hervorhebung: Sie wird so gezeichnet,
ihr Reiter wird markiert, die Glocke des Terminals klingelt, und solange das Terminal nicht im Vordergrund ist, meldet
eine Desktop-Benachrichtigung sie. Eine private Nachricht zählt als eine.

## Netzwerke

*Netzwerke...* listet die gespeicherten Netzwerke auf, die in `networks.toml` im Datenverzeichnis des Plugins
(`~/.local/share/navigator/plugin-data/irc/`) liegen. *Hinzu...* und *Bearb...* öffnen ein Netzwerk:

- *Server*: der Reihe nach versucht, durch Kommas getrennt, so geschrieben, wie *Verbinden...* sie annimmt.
- *Nick* und *Alternative Nicks*: der genommene Nick und die, die versucht werden, wenn er schon vergeben ist (danach
  der Nick mit angehängtem `_`). Leer gelassen, ist der Nick der aus der Einstellung *Nick*.
- *Benutzername*, *Echter Name*: was `WHOIS` zeigt.
- *SASL*: Anmeldung bei den Diensten des Netzwerks, bevor irgendetwas betreten wird -- *PLAIN* mit dem *Konto* (sonst
  dem Nick) und seinem Passwort oder *EXTERNAL* mit dem Client-*Zertifikat* (eine PEM-Datei mit ihrem Schlüssel, die
  auch TLS vorzeigt).
- Die Passwörter für *Server*, *SASL* und *NickServ*: im Schlüsselbund des Desktops aufbewahrt, nie in der Datei.
  Ohne Schlüsselbund wird nichts aufbewahrt, und die SASL- und NickServ-Passwörter werden beim Verbinden mit dem
  Netzwerk abgefragt.
- *Auto-Join*: die Kanäle, die nach dem Verbinden betreten werden, durch Kommas getrennt; `#channel key` für einen mit
  Schlüssel.
- *Befehle*: nach dem Verbinden getippt, vor dem Betreten: `/mode me +x; /msg HostServ ON`, durch `;` getrennt.
- *Bei NickServ identifizieren*: `IDENTIFY` wird nach dem Verbinden an NickServ geschickt, für ein Netzwerk ohne SASL.
- *Beim Start verbinden*: Verbindung, sobald Navigator startet (wenn die Einstellung *Beim Start verbinden* an ist).

Eine abgerissene Verbindung wird wieder hergestellt, nach einer Wartezeit, die jedes Mal wächst, und die betretenen
Kanäle werden wieder betreten. Ein Server, der zwei Minuten schweigt, wird gefragt, ob er noch da ist; schweigt er zwei
weitere Minuten, wird er verlassen und neu verbunden. Was gesendet wird, geht im Takt des Servers hinaus, sodass ein
langes Einfügen nicht für Flooding gehalten wird.

*Optionen > Desktop speichern* behält das Fenster jedes Netzwerks und seine Reiter: Beim Laden des Desktops wird
wieder verbunden und werden die Kanäle wieder betreten.

## Logs

Die Zeilen jedes Reiters werden in `logs/NETWORK/TAB/YYYY-MM-DD.log` im Datenverzeichnis des Plugins geschrieben, als
reiner Text, eine Zeile je Eintrag -- `12:00:05 <ada> morning all` --, den `F3` zeigt. Wenn ein Reiter wieder geöffnet
wird, werden seine letzten Zeilen aus seinen Logs zurückgelesen, über einer Zeile *Zeilen aus dem Log*. *Log für
jeden Reiter* schaltet die Logs ab.

## DCC

DCC sendet Dateien und Chats direkt zwischen zwei Clients, ohne den Server.

- Bei einer angebotenen Datei wird nachgefragt, mit ihrem Namen und ihrer Größe. Angenommen, kommt sie in das
  *Download-Verzeichnis* -- sonst in das Download-Verzeichnis des Desktops, sonst nach `downloads` im
  Datenverzeichnis des Plugins --, unter einem eigenen Namen, wenn dort schon eine liegt; liegt dort eine kürzere
  Datei dieses Namens, wird der Rest davon angefordert.
- `/dcc send nick file` oder *Per IRC-DCC senden...* auf einer Datei im Kontextmenü eines Panels bietet eine Datei
  an; `/dcc send nick` allein fragt, welche, und schlägt zuerst die Datei unter dem Cursor des Panels vor.
- `/dcc chat nick` oder ein angebotener und angenommener Chat öffnet einen Reiter namens `=nick`, in dem das Getippte
  direkt an den anderen geht.
- *Übertragungen* listet jede Übertragung: empfangen (`<-`) oder gesendet (`->`), wie viel davon, wie schnell oder
  wie sie endete. `Del` bricht die unter dem Cursor ab.

Hinter einem Router muss der andere Client diesen erreichen können: Setzen Sie *DCC-Ports* (`5000-5010`) und leiten
Sie sie an diesen Computer weiter, und *DCC-Adresse* auf die Adresse, die von außen gesehen wird.

## Einstellungen

*Optionen > Einstellungen > IRC-Client* enthält den Standard-*Nick* und *Echter Name*, die *Quit-Nachricht*, die
*Hervorhebungswörter* (durch Kommas getrennt), wie die Zeit jeder Zeile gezeigt wird (*Zeitformat*, als `%H:%M`; leer
für keine), wie viele Zeilen jeder Reiter behält, und die Schalter: *mIRC-Farben zeigen*, *Klingeln bei
Hervorhebung*, *Benachrichtigen bei Hervorh.*, *Log für jeden Reiter* und *Beim Start verbinden*; dazu für DCC
*Download-Verzeichnis*, *DCC-Ports* und *DCC-Adresse*.
