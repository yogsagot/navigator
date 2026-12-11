# IRC-klient

![Et IRC-netværks vindue: en fane til dets status, til hver kanal og til hver privat samtale, en kanals linjer med dens medlemmer ved siden af, og linjen man skriver på](shots/irc-channel.svg)

IRC-klienten taler IRC, som mIRC gør: et vindue til hvert netværk, med en fane til netværkets status og én til hver
kanal og hver privat samtale. En kanals medlemmer står ved siden af dens linjer, og det, der skrives på linjen
nederst, siges i den viste fane eller udføres, når det er en `/command`. *Værktøjer > Plugins > IRC-klient* har:

| Punkt | Hvad det gør |
|---|---|
| *Forbind...* | Et gemt netværk eller en indtastet server (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) med det kaldenavn, der skal bruges |
| *Netværk...* | De gemte netværk: deres servere, kaldenavne, adgangskoder og de kanaler, de deltager i |
| *Overførsler* | Filerne modtaget og sendt med DCC, hvor langt hver er nået, eller hvordan den endte |

Et netværk, der allerede er åbent, hentes frem i stedet for at blive åbnet igen. En server indtastet uden port nås
med TLS på 6697; `+` foran en port beder om TLS på den, og 6697 og 7000 har det altid.

## IRC-vinduet

Fanerne står på øverste linje: netværkets status først, så kanalerne og de private samtaler i den rækkefølge, de
blev åbnet. En fane med noget nyt i er markeret; en kanal, klienten ikke længere er i, vises i klammer. Linjen under
fanerne er kanalens emne, eller serveren og dens forsinkelse i statussen.

| Tast | Hvad den gør |
|---|---|
| `Enter` | Siger det skrevne, eller udfører `/command` |
| `Up`, `Down` | Det, der tidligere er skrevet i denne fane |
| `Tab` | Fuldfører ordet før markøren: et kaldenavn (de, der talte sidst, først; i starten af linjen efterfulgt af `: `), en `#channel` eller en `/command`. `Tab` igen tilbyder den næste |
| `PgUp`, `PgDn` | Ruller linjerne; rullet op tælles det, der ankommer, nederst til højre |
| `Ctrl+End` | Tilbage til den nyeste linje |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Den næste fane, den forrige |
| `Alt+1`...`Alt+9` | Fanen med det nummer |
| `Ctrl+W` | Lukker fanen: en kanal forlades, en privat samtale glemmes; i statussen lukkes vinduet |

Hver fane beholder det, der var halvt skrevet i den. Vinduets menu *IRC* har *Deltag...*, *Åbn privat samtale...*,
*Kaldenavn...*, *Væk*, *Kanalliste*, fanerne, *Snak med kaldenavn* og *Whois kaldenavn* for kaldenavnet under
listens markør, *Forbind igen*, *Afbryd forbindelse* og *Luk*; `Enter` på et kaldenavn i listen åbner en privat
samtale med vedkommende. At lukke et forbundet vindue spørger først og forlader så netværket med
afslutningsbeskeden.

En linje, der ikke begynder med `/`, siges til fanen. Disse kommandoer er klientens egne; alle andre sendes til
serveren, som de er skrevet (`/knock #channel` er `KNOCK #channel`), og `//text` siger teksten med skråstreg og det
hele.

| Kommando | Hvad den gør |
|---|---|
| `/join #channel [key]` | Deltager i en kanal (`#` kan udelades); flere med kommaer |
| `/part [#channel] [reason]` | Forlader kanalen |
| `/msg nick text`, `/query nick [text]` | Siger noget privat; `/query` åbner dens fane |
| `/me text` | En handling: *\* me vinker* |
| `/notice target text`, `/ctcp nick command` | En notits, en CTCP-forespørgsel (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Skifter kaldenavn |
| `/topic [text]` | Viser eller sætter kanalens emne |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Smider ud, udelukker (et kaldenavn gøres til `nick!*@*`), begge dele |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Giver eller fratager `@` og `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Tilstande; en invitation |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Hvem nogen er; hvem der er i en kanal; serverens kanaler |
| `/away [text]`, `/back` | Væk med en besked, og tilbage |
| `/dcc send nick [file]`, `/dcc chat nick` | Sender en fil, tilbyder en chat (se *DCC* nedenfor) |
| `/clear`, `/close` | Tømmer fanen (her, ikke dens log); lukker den |
| `/quit [reason]` | Forlader netværket; vinduet bliver |
| `/raw line` | Sender en linje til serveren, som den er |

Fed skrift og farver sendt af andre vises, som mIRC viser dem (indstillingen *Vis mIRC-farver* slår dem fra). For at
sende dem skriver du `%B` for fed, `%C` og et farvenummer for farve (`%C4red`), `%I` kursiv, `%U` understregning,
`%R` omvendt, `%O` for at afslutte dem alle, og `%%` for et procenttegn: `Ctrl+B` og `Ctrl+K` er Navigators egne
taster.

En linje, der nævner kaldenavnet eller et af *Fremhævningsord*, er en fremhævning: den males sådan, dens fane
markeres, terminalens klokke ringer, og mens terminalen ikke er forrest, fortæller en skrivebordsnotifikation om den.
En privat besked tæller som en.

## Netværk

*Netværk...* viser de gemte netværk, i `networks.toml` i pluginets datamappe
(`~/.local/share/navigator/plugin-data/irc/`). *Tilføj...* og *Redigér...* åbner ét netværk:

- *Servere*: prøves efter tur, med komma imellem, skrevet som *Forbind...* tager dem.
- *Kaldenavn* og *Alternative kaldenavne*: det kaldenavn, der bruges, og dem, der prøves, når det er optaget (derefter
  kaldenavnet med `_` tilføjet). Står det tomt, er kaldenavnet indstillingen *Kaldenavn*.
- *Brugernavn*, *Rigtigt navn*: det, `WHOIS` viser.
- *SASL*: login hos netværkets tjenester, før der deltages i noget -- *PLAIN* med *Konto* (ellers kaldenavnet) og
  dens adgangskode, eller *EXTERNAL* med klientens *Certifikat* (en PEM-fil med dens nøgle, som TLS også fremviser).
- *Serveradgangskode*, *SASL-adgangskode* og *NickServ-adgangskode*: gemmes i skrivebordets nøglering, aldrig i
  filen. Uden nøglering gemmes intet, og der spørges om SASL- og NickServ-adgangskoderne, når der forbindes til
  netværket.
- *Deltag automatisk*: kanalerne, der deltages i efter forbindelsen, med komma imellem; `#channel key` for en med
  nøgle.
- *Kommandoer*: skrives efter forbindelsen, før der deltages: `/mode me +x; /msg HostServ ON`, med `;` imellem.
- *Identificér hos NickServ*: `IDENTIFY` sendes til NickServ efter forbindelsen, for et netværk uden SASL.
- *Forbind ved start*: der forbindes, når Navigator starter (med indstillingen *Forbind ved start* slået til).

En forbindelse, der falder ud, oprettes igen efter en ventetid, der bliver længere hver gang, og de kanaler, der var
deltaget i, deltages der i igen. En server, der har været stille i to minutter, bliver spurgt, om den er der; er den
stille to minutter mere, forlades den, og der forbindes igen. Det, der sendes, går ud i serverens tempo, så en lang
indsættelse ikke tages for flooding.

*Valg > Gem skrivebordet* gemmer hvert netværks vindue og dets faner: når skrivebordet indlæses, forbindes der igen,
og kanalerne deltages der i igen.

## Logge

Hver fanes linjer skrives til `logs/NETWORK/TAB/YYYY-MM-DD.log` i pluginets datamappe, som ren tekst, en linje ad
gangen -- `12:00:05 <ada> morning all` --, som `F3` viser. Når en fane åbnes igen, læses dens seneste linjer tilbage
fra dens logge, over en linje *Linjer fra loggen*. *Log hver fane* slår loggene fra.

## DCC

DCC sender filer, og chats, direkte mellem to klienter, uden serveren.

- Om en tilbudt fil spørges der, med dens navn og størrelse. Accepteret havner den i *Downloadmappe* -- ellers
  skrivebordets downloadmappe, ellers `downloads` i pluginets datamappe --, under et andet navn, når der allerede er
  en med det navn; ligger der en kortere fil med det navn, bedes der om resten af den.
- `/dcc send nick file`, eller *Send med IRC DCC...* i højrekliksmenuen for en fil i et panel, tilbyder en fil;
  `/dcc send nick` alene spørger hvilken, og tilbyder først filen under panelets markør.
- `/dcc chat nick`, eller en chat tilbudt og accepteret, åbner en fane ved navn `=nick`, hvor det skrevne går direkte
  til den anden.
- *Overførsler* viser hver overførsel: modtaget (`<-`) eller sendt (`->`), hvor meget af den, hvor hurtigt, eller
  hvordan den endte. `Del` annullerer den under markøren.

Bag en router skal den anden klient kunne nå denne: sæt *DCC-porte* (`5000-5010`) og videresend dem til denne
computer, og *DCC-adresse* til den adresse, omverdenen ser.

## Indstillinger

*Valg > Indstillinger > IRC-klient* har standardværdierne for *Kaldenavn* og *Rigtigt navn*, *Afslutningsbesked*,
*Fremhævningsord* (med komma imellem), hvordan hver linjes tid vises (*Tidsformat*, som `%H:%M`; tomt for ingen),
hvor mange linjer hver fane beholder, og kontakterne: *Vis mIRC-farver*, *Bip ved fremhævning*, *Giv besked ved
fremhævning*, *Log hver fane* og *Forbind ved start*; samt DCC's *Downloadmappe*, *DCC-porte* og *DCC-adresse*.
