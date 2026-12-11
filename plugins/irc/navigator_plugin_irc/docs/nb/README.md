# IRC-klient

![Et IRC-nettverks vindu: en fane for statusen, for hver kanal og for hver privat samtale, en kanals linjer med medlemmene ved siden av, og linjen man skriver på](shots/irc-channel.svg)

IRC-klienten snakker IRC slik mIRC gjør: et vindu for hvert nettverk, med en fane for nettverkets status og én for
hver kanal og hver privat samtale. En kanals medlemmer står ved siden av linjene dens, og det som skrives på linjen
nederst, sies i fanen som vises, eller utføres når det er en `/command`. *Verktøy > Utvidelser > IRC-klient* har:

| Oppføring | Hva den gjør |
|---|---|
| *Koble til...* | Et lagret nettverk, eller en server skrevet inn (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) med kallenavnet som skal brukes |
| *Nettverk...* | De lagrede nettverkene: serverne, kallenavnene, passordene og kanalene de blir med i |
| *Overføringer* | Filene mottatt og sendt med DCC, hvor langt hver har kommet eller hvordan den endte |

Et nettverk som allerede er åpent, hentes fram i stedet for å åpnes på nytt. En server skrevet inn uten port nås med
TLS på 6697; `+` foran en port ber om TLS på den, og 6697 og 7000 har det alltid.

## IRC-vinduet

Fanene står på øverste linje: nettverkets status først, så kanalene og de private samtalene i den rekkefølgen de ble
åpnet. En fane med noe nytt i er merket; en kanal klienten ikke lenger er i, vises i hakeparentes. Linjen under
fanene er kanalens emne, eller serveren og forsinkelsen dens i statusen.

| Tast | Hva den gjør |
|---|---|
| `Enter` | Sier det som er skrevet, eller utfører `/command` |
| `Up`, `Down` | Det som er skrevet i denne fanen før |
| `Tab` | Fullfører ordet foran markøren: et kallenavn (de som snakket sist først; i starten av linjen etterfulgt av `: `), en `#channel` eller en `/command`. `Tab` igjen tilbyr den neste |
| `PgUp`, `PgDn` | Ruller linjene; rullet opp telles det som kommer, nede til høyre |
| `Ctrl+End` | Tilbake til den nyeste linjen |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Neste fane, den forrige |
| `Alt+1`...`Alt+9` | Fanen med det nummeret |
| `Ctrl+W` | Lukker fanen: en kanal forlates, en privat samtale glemmes; i statusen lukkes vinduet |

Hver fane beholder det som var halvveis skrevet i den. Vinduets meny *IRC* har *Bli med...*, *Åpne privat
samtale...*, *Endre kallenavn...*, *Borte*, *Kanalliste*, fanene, *Prat med kallenavn* og *Whois kallenavn* for
kallenavnet under listens markør, *Koble til igjen*, *Koble fra* og *Lukk*; `Enter` på et kallenavn i listen åpner
en privat samtale med vedkommende. Å lukke et tilkoblet vindu spør først og forlater så nettverket med
avslutningsmeldingen.

En linje som ikke begynner med `/`, sies til fanen. Disse kommandoene er klientens egne; alle andre sendes til
serveren slik de er skrevet (`/knock #channel` er `KNOCK #channel`), og `//text` sier teksten, skråstrek og alt.

| Kommando | Hva den gjør |
|---|---|
| `/join #channel [key]` | Blir med i en kanal (`#` kan utelates); flere med komma |
| `/part [#channel] [reason]` | Forlater kanalen |
| `/msg nick text`, `/query nick [text]` | Sier noe privat; `/query` åpner fanen for det |
| `/me text` | En handling: *\* me vinker* |
| `/notice target text`, `/ctcp nick command` | En notis, en CTCP-forespørsel (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Bytter kallenavn |
| `/topic [text]` | Viser eller setter kanalens emne |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Kaster ut, utestenger (et kallenavn gjøres til `nick!*@*`), begge deler |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Gir eller tar `@` og `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Moduser; en invitasjon |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Hvem noen er; hvem som er i en kanal; serverens kanaler |
| `/away [text]`, `/back` | Borte med en melding, og tilbake |
| `/dcc send nick [file]`, `/dcc chat nick` | Sender en fil, tilbyr en chat (se *DCC* nedenfor) |
| `/clear`, `/close` | Tømmer fanen (her, ikke loggen dens); lukker den |
| `/quit [reason]` | Forlater nettverket; vinduet blir |
| `/raw line` | Sender en linje til serveren slik den er |

Fet skrift og farger sendt av andre vises slik mIRC viser dem (innstillingen *Vis mIRC-farger* slår dem av). For å
sende dem skriver du `%B` for fet, `%C` og et fargenummer for farge (`%C4red`), `%I` kursiv, `%U` understreking,
`%R` invertert, `%O` for å avslutte dem alle, og `%%` for et prosenttegn: `Ctrl+B` og `Ctrl+K` er Navigators egne
taster.

En linje som nevner kallenavnet, eller et av *Uthevingsord*, er en utheving: den males slik, fanen dens merkes,
terminalens bjelle ringer, og mens terminalen ikke er i forgrunnen, forteller et skrivebordsvarsel om den. En privat
melding teller som en.

## Nettverk

*Nettverk...* viser de lagrede nettverkene, i `networks.toml` i utvidelsens datamappe
(`~/.local/share/navigator/plugin-data/irc/`). *Legg til...* og *Rediger...* åpner ett nettverk:

- *Servere*: prøves etter tur, med komma mellom, skrevet slik *Koble til...* tar dem.
- *Kallenavn* og *Alternative kallenavn*: kallenavnet som brukes, og de som prøves når det er opptatt (deretter
  kallenavnet med `_` lagt til). Står det tomt, er kallenavnet innstillingen *Kallenavn*.
- *Brukernavn*, *Ekte navn*: det `WHOIS` viser.
- *SASL*: innlogging hos nettverkets tjenester før man blir med i noe -- *PLAIN* med *Konto* (ellers kallenavnet)
  og passordet, eller *EXTERNAL* med klientens *Sertifikat* (en PEM-fil med nøkkelen, som TLS også viser fram).
- *Serverpassord*, *SASL-passord* og *NickServ-passord*: lagres i skrivebordets nøkkelring, aldri i filen. Uten
  nøkkelring lagres ingenting, og SASL- og NickServ-passordene spørres om når man kobler til nettverket.
- *Bli med automatisk*: kanalene man blir med i når tilkoblingen er klar, med komma mellom; `#channel key` for en med
  nøkkel.
- *Kommandoer*: skrives når tilkoblingen er klar, før man blir med: `/mode me +x; /msg HostServ ON`, med `;` mellom.
- *Identifiser hos NickServ*: `IDENTIFY` sendes til NickServ når tilkoblingen er klar, for et nettverk uten SASL.
- *Koble til ved oppstart*: kobles til når Navigator starter (med innstillingen *Koble til ved oppstart* på).

En tilkobling som faller ut, opprettes igjen etter en ventetid som blir lengre for hver gang, og kanalene man var med
i, blir man med i igjen. En server som har vært stille i to minutter, blir spurt om den er der; er den stille to
minutter til, forlates den og kobles til på nytt. Det som sendes, går ut i serverens tempo, så et langt innlimt
stykke ikke tas for flooding.

*Alternativer > Lagre skrivebordet* tar vare på hvert nettverks vindu og fanene: når skrivebordet lastes, kobles det
til igjen og blir med i kanalene igjen.

## Logger

Hver fanes linjer skrives til `logs/NETWORK/TAB/YYYY-MM-DD.log` i utvidelsens datamappe, som ren tekst, én linje om
gangen -- `12:00:05 <ada> morning all` --, som `F3` viser. Når en fane åpnes igjen, leses de siste linjene tilbake
fra loggene, over en linje *Linjer fra loggen*. *Logg hver fane* slår av loggene.

## DCC

DCC sender filer, og chatter, direkte mellom to klienter, uten serveren.

- For en tilbudt fil spørres det, med navnet og størrelsen. Godtatt havner den i *Nedlastingsmappe* -- ellers
  skrivebordets nedlastingsmappe, ellers `downloads` i utvidelsens datamappe --, under et annet navn når det allerede
  finnes en med det navnet; ligger det en kortere fil med det navnet der, bes det om resten av den.
- `/dcc send nick file`, eller *Send med IRC DCC...* i høyreklikkmenyen for en fil i et panel, tilbyr en fil;
  `/dcc send nick` alene spør hvilken, og tilbyr først filen under panelets markør.
- `/dcc chat nick`, eller en chat tilbudt og godtatt, åpner en fane med navnet `=nick`, der det som skrives går rett
  til den andre.
- *Overføringer* viser hver overføring: mottatt (`<-`) eller sendt (`->`), hvor mye av den, hvor fort, eller hvordan
  den endte. `Del` avbryter den under markøren.

Bak en ruter må den andre klienten nå denne: sett *DCC-porter* (`5000-5010`) og videresend dem til denne datamaskinen,
og *DCC-adresse* til adressen omverdenen ser.

## Innstillinger

*Alternativer > Innstillinger > IRC-klient* har standardverdiene for *Kallenavn* og *Ekte navn*,
*Avslutningsmelding*, *Uthevingsord* (med komma mellom), hvordan hver linjes tid vises (*Tidsformat*, som `%H:%M`;
tomt for ingen), hvor mange linjer hver fane beholder, og bryterne: *Vis mIRC-farger*, *Bjelle ved utheving*,
*Varsle ved utheving*, *Logg hver fane* og *Koble til ved oppstart*; samt DCC sine *Nedlastingsmappe*, *DCC-porter*
og *DCC-adresse*.
