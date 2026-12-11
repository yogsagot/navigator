# IRC-client

![Het venster van een IRC-netwerk: een tabblad voor de status, een voor elk kanaal en elk privégesprek, de regels van een kanaal met de leden ernaast, en de regel om in te typen](shots/irc-channel.svg)

De IRC-client spreekt IRC zoals mIRC dat doet: een venster voor elk netwerk, met een tabblad voor de status van het
netwerk en een voor elk kanaal en elk privégesprek (een *query* in IRC). De leden van een kanaal staan naast de
regels, en wat in de regel onderaan wordt getypt, wordt gezegd in het getoonde tabblad, of uitgevoerd als het een
`/command` is. *Hulpmiddelen > Plugins > IRC-client* bevat:

| Item | Wat het doet |
|---|---|
| *Verbinden...* | Een bewaard netwerk, of een ingetypte server (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) met de nick die genomen wordt |
| *Netwerken...* | De bewaarde netwerken: hun servers, nicks, wachtwoorden en de kanalen die ze betreden |
| *Overdrachten* | De via DCC ontvangen en verstuurde bestanden, hoe ver elk is of hoe het afliep |

Een netwerk dat al open is, wordt naar voren gehaald in plaats van nog eens geopend. Een server die zonder poort is
ingetypt, wordt met TLS op 6697 bereikt; `+` voor een poort vraagt om TLS daarop, en 6697 en 7000 hebben het altijd.

## Het IRC-venster

De tabbladen staan op de bovenste regel: eerst de status van het netwerk, dan de kanalen en privégesprekken in de
volgorde waarin ze geopend zijn. Een tabblad met iets nieuws erin is gemarkeerd; een kanaal waar de client niet meer
in zit, staat tussen haken. De regel onder de tabbladen is het onderwerp van het kanaal, of in de status de server en
zijn vertraging (lag).

| Toets | Wat het doet |
|---|---|
| `Enter` | Zeggen wat getypt is, of het `/command` uitvoeren |
| `Up`, `Down` | Wat eerder in dit tabblad getypt is |
| `Tab` | Het woord voor de cursor aanvullen: een nick (wie het laatst sprak eerst; aan het begin van de regel gevolgd door `: `), een `#channel` of een `/command`. Nog eens `Tab` biedt de volgende |
| `PgUp`, `PgDn` | Door de regels schuiven; omhoog geschoven wordt wat binnenkomt rechtsonder geteld |
| `Ctrl+End` | Terug naar de nieuwste regel |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Het volgende tabblad, het vorige |
| `Alt+1`...`Alt+9` | Het tabblad met dat nummer |
| `Ctrl+W` | Het tabblad sluiten: een kanaal wordt verlaten, een privégesprek vergeten; op de status wordt het venster gesloten |

Elk tabblad houdt vast wat er half in getypt is. Het menu *IRC* van het venster bevat *Betreden...*, *Privégesprek
openen...*, *Nick...*, *Afwezig*, *Kanalenlijst*, de tabbladen, *Privé met nick* en *Whois van nick* voor de nick
onder de cursor van de lijst, *Opnieuw verbinden*, *Verbinding verbreken* en *Sluiten*; `Enter` op een nick in de
lijst opent een privégesprek met die nick. Een verbonden venster sluiten vraagt eerst om bevestiging en verlaat dan
het netwerk met het quit-bericht.

Een regel die niet met `/` begint, wordt in het tabblad gezegd. Deze opdrachten zijn van de client zelf; elke andere
wordt naar de server gestuurd zoals ze getypt is (`/knock #channel` wordt `KNOCK #channel`), en `//text` zegt de
tekst, schuine streep incluis.

| Opdracht | Wat het doet |
|---|---|
| `/join #channel [key]` | Een kanaal betreden (`#` mag wegblijven); meerdere met komma's |
| `/part [#channel] [reason]` | Het kanaal verlaten |
| `/msg nick text`, `/query nick [text]` | Iets privé zeggen; `/query` opent het tabblad ervan |
| `/me text` | Een actie: *\* me zwaait* |
| `/notice target text`, `/ctcp nick command` | Een notice, een CTCP-verzoek (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | De nick wijzigen |
| `/topic [text]` | Het onderwerp van het kanaal tonen of instellen |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Eruit zetten, verbannen (van een nick wordt `nick!*@*` gemaakt), allebei |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | `@` en `+` geven of afnemen |
| `/mode [target] modes`, `/invite nick [#channel]` | Modi; een uitnodiging |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Wie iemand is; wie er in een kanaal zit; de kanalen van de server |
| `/away [text]`, `/back` | Afwezig met een bericht, en terug |
| `/dcc send nick [file]`, `/dcc chat nick` | Een bestand sturen, een chat aanbieden (zie *DCC* hieronder) |
| `/clear`, `/close` | Het tabblad leegmaken (hier, niet het log ervan); het sluiten |
| `/quit [reason]` | Het netwerk verlaten; het venster blijft |
| `/raw line` | Een regel zoals hij is naar de server sturen |

Vet en kleuren die anderen sturen, worden getoond zoals mIRC ze toont (de instelling *mIRC-kleuren tonen* zet ze
uit). Om ze te sturen typt u `%B` voor vet, `%C` en een kleurnummer voor kleur (`%C4red`), `%I` cursief, `%U`
onderstreept, `%R` omgekeerd, `%O` om ze allemaal te beëindigen, en `%%` voor een procentteken: `Ctrl+B` en `Ctrl+K`
zijn toetsen van Navigator zelf.

Een regel die de nick noemt, of een van de *Markeerwoorden*, is een markering: hij wordt zo getekend, het tabblad
wordt gemarkeerd, de bel van de terminal gaat, en zolang de terminal niet vooraan staat, meldt een
bureaubladmelding het. Een privébericht telt als een markering.

## Netwerken

*Netwerken...* toont de bewaarde netwerken, in `networks.toml` in de gegevensmap van de plugin
(`~/.local/share/navigator/plugin-data/irc/`). *Toevoegen...* en *Bewerken...* openen één netwerk:

- *Servers*: om de beurt geprobeerd, gescheiden door komma's, geschreven zoals *Verbinden...* ze aanneemt.
- *Nick* en *Alternatieve nicks*: de nick die genomen wordt, en de nicks die geprobeerd worden als die al bezet is
  (daarna de nick met `_` erachter). Leeg gelaten is de nick die van de instelling *Nick*.
- *Gebruikersnaam*, *Echte naam*: wat `WHOIS` toont.
- *SASL*: aanmelden bij de diensten van het netwerk voordat er iets betreden wordt -- *PLAIN* met het *Account*
  (anders de nick) en het wachtwoord ervan, of *EXTERNAL* met het client-*Certificaat* (een PEM-bestand met de
  sleutel erbij, dat TLS ook toont).
- De wachtwoorden voor *Server*, *SASL* en *NickServ*: bewaard in de sleutelbos van het bureaublad, nooit in het
  bestand. Zonder sleutelbos wordt niets bewaard, en worden de SASL- en NickServ-wachtwoorden gevraagd bij het
  verbinden met het netwerk.
- *Auto-join*: de kanalen die na het verbinden betreden worden, gescheiden door komma's; `#channel key` voor een
  kanaal met sleutel.
- *Opdrachten*: getypt na het verbinden, voor het betreden: `/mode me +x; /msg HostServ ON`, gescheiden door `;`.
- *Identificeren bij NickServ*: `IDENTIFY` wordt na het verbinden naar NickServ gestuurd, voor een netwerk zonder
  SASL.
- *Verbinden bij start*: er wordt verbonden zodra Navigator start (met de instelling *Verbinden bij start* aan).

Een verbinding die wegvalt, wordt opnieuw gemaakt, na een wachttijd die elke keer langer wordt, en de kanalen die
betreden waren, worden opnieuw betreden. Aan een server die twee minuten stil is, wordt gevraagd of hij er nog is;
nog twee minuten stil, en hij wordt verlaten en er wordt opnieuw verbonden. Wat verstuurd wordt, gaat in het tempo
van de server de deur uit, zodat lang plakken niet voor flooding wordt gehouden.

*Opties > Bureaublad opslaan* bewaart het venster van elk netwerk en de tabbladen ervan: het bureaublad laden
verbindt opnieuw en betreedt de kanalen opnieuw.

## Logs

De regels van elk tabblad worden geschreven naar `logs/NETWORK/TAB/YYYY-MM-DD.log` in de gegevensmap van de plugin,
als platte tekst, één regel per bericht -- `12:00:05 <ada> morning all` --, die `F3` toont. Als een tabblad opnieuw
opengaat, worden de laatste regels uit de logs teruggelezen, boven een regel *Regels uit het log*. *Log per tabblad*
zet de logs uit.

## DCC

DCC stuurt bestanden, en chats, rechtstreeks tussen twee clients, zonder de server.

- Bij een aangeboden bestand wordt gevraagd, met de naam en de grootte. Aangenomen gaat het naar de *Downloadmap* --
  anders de downloadmap van het bureaublad, anders `downloads` in de gegevensmap van de plugin --, onder een eigen
  naam als er al een met die naam staat; staat er een korter bestand met die naam, dan wordt de rest ervan gevraagd.
- `/dcc send nick file`, of *Via IRC-DCC sturen...* op een bestand in het contextmenu van een paneel, biedt een
  bestand aan; `/dcc send nick` alleen vraagt welk, met eerst het bestand onder de cursor van het paneel.
- `/dcc chat nick`, of een aangeboden en aangenomen chat, opent een tabblad met de naam `=nick`, waar wat getypt
  wordt rechtstreeks naar de ander gaat.
- *Overdrachten* toont elke overdracht: ontvangen (`<-`) of verstuurd (`->`), hoeveel ervan, hoe snel, of hoe het
  afliep. `Del` breekt die onder de cursor af.

Achter een router moet de andere client deze kunnen bereiken: stel *DCC-poorten* in (`5000-5010`) en stuur ze door
naar deze computer, en *DCC-adres* op het adres dat buiten gezien wordt.

## Instellingen

*Opties > Instellingen > IRC-client* bevat de standaard-*Nick* en *Echte naam*, het *Quit-bericht*, de
*Markeerwoorden* (gescheiden door komma's), hoe de tijd van elke regel getoond wordt (*Tijdnotatie*, als `%H:%M`;
leeg voor geen), hoeveel regels elk tabblad bewaart, en de schakelaars: *mIRC-kleuren tonen*, *Bel bij markering*,
*Melding bij markering*, *Log per tabblad* en *Verbinden bij start*; en voor DCC de *Downloadmap*, *DCC-poorten* en
*DCC-adres*.
