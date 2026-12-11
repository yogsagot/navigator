# IRC-klient

![Ett IRC-nätverks fönster: en flik för dess status, för varje kanal och för varje privat samtal, en kanals rader med dess medlemmar bredvid, och raden att skriva på](shots/irc-channel.svg)

IRC-klienten talar IRC som mIRC gör: ett fönster för varje nätverk, med en flik för nätverkets status och en för
varje kanal och varje privat samtal. En kanals medlemmar listas bredvid dess rader, och det som skrivs på raden
längst ned sägs i den flik som visas, eller utförs när det är ett `/command`. *Verktyg > Insticksprogram >
IRC-klient* har:

| Post | Vad den gör |
|---|---|
| *Anslut...* | Ett sparat nätverk, eller en inskriven server (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) med smeknamnet att använda |
| *Nätverk...* | De sparade nätverken: deras servrar, smeknamn, lösenord och kanalerna de går med i |
| *Överföringar* | Filerna som tagits emot och skickats med DCC, hur långt var och en kommit eller hur den slutade |

Ett nätverk som redan är öppet tas fram i stället för att öppnas igen. En server som skrivs in utan port nås med
TLS på 6697; `+` före en port begär TLS på den, och 6697 och 7000 har det alltid.

## IRC-fönstret

Flikarna finns på översta raden: nätverkets status först, sedan kanalerna och de privata samtalen i den ordning de
öppnades. En flik med något nytt i är markerad; en kanal som klienten inte längre är med i visas inom hakparentes.
Raden under flikarna är kanalens ämne, eller servern och dess fördröjning i statusen.

| Tangent | Vad den gör |
|---|---|
| `Enter` | Säger det som skrivits, eller utför `/command` |
| `Up`, `Down` | Det som skrivits i den här fliken tidigare |
| `Tab` | Kompletterar ordet före markören: ett smeknamn (de som talade senast först; i radens början följt av `: `), en `#channel` eller ett `/command`. `Tab` igen erbjuder nästa |
| `PgUp`, `PgDn` | Rullar raderna; uppåtrullat räknas det som kommer längst ned till höger |
| `Ctrl+End` | Tillbaka till den nyaste raden |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Nästa flik, den föregående |
| `Alt+1`...`Alt+9` | Fliken med det numret |
| `Ctrl+W` | Stänger fliken: en kanal lämnas, ett privat samtal glöms; i statusen stängs fönstret |

Varje flik behåller det som halvt skrivits i den. Fönstrets meny *IRC* har *Gå med...*, *Öppna privat samtal...*,
*Smeknamn...*, *Borta*, *Kanallista*, flikarna, *Prata med smeknamn* och *Whois smeknamn* för smeknamnet under
listans markör, *Anslut igen*, *Koppla från* och *Stäng*; `Enter` på ett smeknamn i listan öppnar ett privat samtal
med dem. Att stänga ett anslutet fönster frågar först och lämnar sedan nätverket med avslutsmeddelandet.

En rad som inte börjar med `/` sägs till fliken. De här kommandona är klientens egna; alla andra skickas till servern
som de skrivs (`/knock #channel` är `KNOCK #channel`), och `//text` säger texten, snedstreck och allt.

| Kommando | Vad det gör |
|---|---|
| `/join #channel [key]` | Går med i en kanal (`#` kan utelämnas); flera med kommatecken |
| `/part [#channel] [reason]` | Lämnar kanalen |
| `/msg nick text`, `/query nick [text]` | Säger något privat; `/query` öppnar dess flik |
| `/me text` | En handling: *\* me vinkar* |
| `/notice target text`, `/ctcp nick command` | Ett meddelande, en CTCP-förfrågan (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Byter smeknamn |
| `/topic [text]` | Visar eller sätter kanalens ämne |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Sparkar ut, bannlyser (ett smeknamn görs till `nick!*@*`), båda |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Ger eller tar `@` och `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Lägen; en inbjudan |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Vem någon är; vilka som är i en kanal; serverns kanaler |
| `/away [text]`, `/back` | Borta med ett meddelande, och tillbaka |
| `/dcc send nick [file]`, `/dcc chat nick` | Skickar en fil, erbjuder en chatt (se *DCC* nedan) |
| `/clear`, `/close` | Tömmer fliken (här, inte dess logg); stänger den |
| `/quit [reason]` | Lämnar nätverket; fönstret blir kvar |
| `/raw line` | Skickar en rad till servern som den är |

Fetstil och färger som andra skickar visas som mIRC visar dem (inställningen *Visa mIRC-färger* stänger av dem). För
att skicka dem skriver du `%B` för fetstil, `%C` och ett färgnummer för färg (`%C4red`), `%I` kursiv, `%U`
understrykning, `%R` omvänt, `%O` för att avsluta dem alla och `%%` för ett procenttecken: `Ctrl+B` och `Ctrl+K` är
Navigators egna tangenter.

En rad som nämner smeknamnet, eller något av *Markeringsord*, är en markering: den målas därefter, dess flik
markeras, terminalens signal ljuder, och medan terminalen inte är i förgrunden berättar en skrivbordsavisering om
den. Ett privat meddelande räknas som en.

## Nätverk

*Nätverk...* listar de sparade nätverken, i `networks.toml` i insticksprogrammets datakatalog
(`~/.local/share/navigator/plugin-data/irc/`). *Lägg till...* och *Redigera...* öppnar ett nätverk:

- *Servrar*: provas i tur och ordning, med kommatecken emellan, skrivna som *Anslut...* tar dem.
- *Smeknamn* och *Alternativa smeknamn*: smeknamnet som används, och de som provas när det är upptaget (sedan
  smeknamnet med `_` tillagt). Lämnat tomt är smeknamnet inställningen *Smeknamn*.
- *Användarnamn*, *Riktigt namn*: det som `WHOIS` visar.
- *SASL*: inloggning i nätverkets tjänster innan man går med i något -- *PLAIN* med *Konto* (annars smeknamnet) och
  dess lösenord, eller *EXTERNAL* med klientens *Certifikat* (en PEM-fil med dess nyckel, som även TLS visar upp).
- *Serverlösenord*, *SASL-lösenord* och *NickServ-lösenord*: sparas i skrivbordets nyckelring, aldrig i filen. Utan
  nyckelring sparas ingenting, och SASL- och NickServ-lösenorden efterfrågas när nätverket ansluts.
- *Gå med automatiskt*: kanalerna att gå med i när anslutningen är klar, med kommatecken emellan; `#channel key` för
  en med nyckel.
- *Kommandon*: skrivs när anslutningen är klar, innan man går med: `/mode me +x; /msg HostServ ON`, med `;` emellan.
- *Identifiera hos NickServ*: `IDENTIFY` skickas till NickServ när anslutningen är klar, för ett nätverk utan SASL.
- *Anslut vid uppstart*: ansluts när Navigator startar (med inställningen *Anslut vid uppstart* på).

En anslutning som bryts upprättas igen, efter en väntan som blir längre varje gång, och kanalerna man var med i går
man med i igen. En server som varit tyst i två minuter tillfrågas om den finns där; är den tyst två minuter till
lämnas den och ansluts igen. Det som skickas går ut i serverns takt, så en lång inklistring tas inte för flooding.

*Alternativ > Spara skrivbordet* behåller varje nätverks fönster och dess flikar: när skrivbordet läses in ansluts
det igen och går med i kanalerna igen.

## Loggar

Varje fliks rader skrivs till `logs/NETWORK/TAB/YYYY-MM-DD.log` i insticksprogrammets datakatalog, som vanlig text
en rad i taget -- `12:00:05 <ada> morning all` --, som `F3` visar. När en flik öppnas igen läses dess senaste rader
tillbaka från dess loggar, ovanför en rad *Rader från loggen*. *Logga varje flik* stänger av loggarna.

## DCC

DCC skickar filer, och chattar, direkt mellan två klienter, utan servern.

- För en erbjuden fil ställs en fråga, med dess namn och storlek. Godkänd hamnar den i *Nedladdningskatalog* --
  annars skrivbordets nedladdningskatalog, annars `downloads` i insticksprogrammets datakatalog --, under ett annat
  namn när det redan finns en med samma namn; finns där en kortare fil med det namnet begärs resten av den.
- `/dcc send nick file`, eller *Skicka med IRC DCC...* i högerklicksmenyn för en fil i en panel, erbjuder en fil;
  `/dcc send nick` ensamt frågar vilken, och erbjuder först filen under panelens markör.
- `/dcc chat nick`, eller en chatt som erbjudits och godkänts, öppnar en flik med namnet `=nick`, där det som skrivs
  går direkt till den andra.
- *Överföringar* listar varje överföring: mottagen (`<-`) eller skickad (`->`), hur mycket av den, hur snabbt,
  eller hur den slutade. `Del` avbryter den under markören.

Bakom en router måste den andra klienten nå den här: ställ in *DCC-portar* (`5000-5010`) och vidarebefordra dem
till den här datorn, och *DCC-adress* till den adress som omvärlden ser.

## Inställningar

*Alternativ > Inställningar > IRC-klient* har standardvärdena för *Smeknamn* och *Riktigt namn*,
*Avslutsmeddelande*, *Markeringsord* (med kommatecken emellan), hur varje rads tid visas (*Tidsformat*, som
`%H:%M`; tomt för ingen), hur många rader varje flik behåller, och omkopplarna: *Visa mIRC-färger*, *Signal vid
markering*, *Avisera vid markering*, *Logga varje flik* och *Anslut vid uppstart*; samt för DCC
*Nedladdningskatalog*, *DCC-portar* och *DCC-adress*.
