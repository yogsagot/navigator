# Klient IRC

![Okno siete IRC: karta jej stavu, karty každého kanála a každého súkromného rozhovoru, riadky kanála so zoznamom jeho členov vedľa a riadok na písanie](shots/irc-channel.svg)

Klient IRC hovorí na IRC tak ako mIRC: okno pre každú sieť, v ňom karta stavu siete a po karte pre každý kanál a
každý *súkromný rozhovor*. Členovia kanála sú vypísaní vedľa jeho riadkov a to, čo sa napíše do riadka dole, sa
povie na zobrazenej karte, alebo sa vykoná, ak je to `/command`.
*Nástroje > Zásuvné moduly > Klient IRC* obsahuje:

| Položka | Čo robí |
|---|---|
| *Pripojiť...* | Uložená sieť alebo zadaný server (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) s prezývkou, ktorú má klient zabrať |
| *Siete...* | Uložené siete: ich servery, prezývky, heslá a kanály, do ktorých vstupujú |
| *Prenosy* | Súbory prijaté a odoslané cez DCC: koľko z každého je hotové alebo ako sa skončil |

Sieť, ktorá je už otvorená, sa presunie do popredia namiesto toho, aby sa otvorila znova. K serveru zadanému bez
portu sa klient pripojí cez TLS na 6697; `+` pred portom si na ňom vyžiada TLS a 6697 a 7000 ho majú vždy.

## Okno IRC

Karty sú na hornom riadku: najprv stav siete, potom kanály a súkromné rozhovory v poradí, v akom sa otvorili.
Karta, na ktorej je niečo nové, je označená; kanál, v ktorom už klient nie je, je zobrazený v hranatých zátvorkách.
Riadok pod kartami je téma kanála, na karte stavu server a jeho oneskorenie.

| Kláves | Čo robí |
|---|---|
| `Enter` | Povie, čo je napísané, alebo vykoná `/command` |
| `Up`, `Down` | Čo sa na tejto karte napísalo predtým |
| `Tab` | Doplní slovo pred kurzorom: prezývku (najprv tí, čo hovorili naposledy; na začiatku riadka s `: ` za ňou), `#channel` alebo `/command`. Ďalší `Tab` ponúkne ďalšie |
| `PgUp`, `PgDn` | Posúva riadky; po posunutí nahor sa to, čo prichádza, počíta vpravo dole |
| `Ctrl+End` | Späť na najnovší riadok |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Ďalšia karta, predchádzajúca |
| `Alt+1`...`Alt+9` | Karta s týmto číslom |
| `Ctrl+W` | Zavrie kartu: z kanála klient odíde, súkromný rozhovor sa zabudne; na karte stavu sa zavrie okno |

Každá karta si pamätá, čo v nej bolo napoly napísané. Ponuka okna *IRC* obsahuje *Vstúpiť do kanála...*,
*Súkromný rozhovor...*, *Prezývka...*, *Neprítomný*, *Zoznam kanálov*, karty, *Rozhovor s prezývkou* a *Whois
prezývky* pre prezývku pod kurzorom zoznamu, *Znova pripojiť*, *Odpojiť* a *Zavrieť*; `Enter` na prezývke v
zozname s ňou otvorí súkromný rozhovor. Zatvorenie pripojeného okna sa najprv opýta, potom opustí sieť so správou
pri odchode.

Riadok, ktorý nezačína `/`, sa povie na karte. Tieto príkazy sú vlastné príkazy klienta; každý iný sa pošle serveru
tak, ako je napísaný (`/knock #channel` je `KNOCK #channel`), a `//text` povie text aj s lomkou.

| Príkaz | Čo robí |
|---|---|
| `/join #channel [key]` | Vstúpi do kanála (`#` možno vynechať); niekoľko oddelených čiarkami |
| `/part [#channel] [reason]` | Opustí kanál |
| `/msg nick text`, `/query nick [text]` | Povie niečo súkromne; `/query` otvorí jeho kartu |
| `/me text` | Akcia: *\* me máva* |
| `/notice target text`, `/ctcp nick command` | Oznámenie (notice), dopyt CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Zmení prezývku |
| `/topic [text]` | Zobrazí alebo nastaví tému kanála |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Vykopnutie, ban (z prezývky sa stane `nick!*@*`), oboje |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Dá alebo vezme `@` a `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Režimy; pozvánka |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kto je kto; kto je v kanáli; kanály servera |
| `/away [text]`, `/back` | Neprítomnosť so správou a návrat |
| `/dcc send nick [file]`, `/dcc chat nick` | Odoslanie súboru, ponuka chatu (pozri *DCC* nižšie) |
| `/clear`, `/close` | Vyprázdni kartu (tu, nie jej záznam); zavrie ju |
| `/quit [reason]` | Opustí sieť; okno zostane |
| `/raw line` | Pošle riadok serveru tak, ako je |

Tučné písmo a farby poslané ostatnými sa zobrazujú tak, ako ich zobrazuje mIRC (nastavenie *Farby mIRC* ich
vypne). Ak ich chcete poslať, napíšte `%B` pre tučné, `%C` a číslo farby pre farbu (`%C4red`), `%I` kurzívu, `%U`
podčiarknutie, `%R` inverziu, `%O` na ukončenie všetkých a `%%` pre znak percenta: `Ctrl+B` a `Ctrl+K` sú vlastné
klávesy Navigatora.

Riadok, ktorý menuje vašu prezývku alebo jedno zo *Slov na zvýraznenie*, je zvýraznenie: tak sa aj vykreslí, jeho
karta sa označí, zaznie zvonček terminálu, a keď terminál nie je v popredí, oznámi to upozornenie pracovnej plochy.
Súkromná správa sa počíta ako zvýraznenie.

## Siete

*Siete...* vypisuje uložené siete, uchovávané v `networks.toml` v dátovom adresári zásuvného modulu
(`~/.local/share/navigator/plugin-data/irc/`). *Pridať...* a *Upraviť...* otvoria jednu sieť:

- *Servery*: skúšajú sa postupne, oddelené čiarkou, zapísané tak, ako ich prijíma *Pripojiť...*.
- *Prezývka* a *Náhradné prezývky*: zaberaná prezývka a tie, ktoré sa skúšajú, keď je obsadená (potom prezývka s
  pridaným `_`). Ak je pole prázdne, prezývka je z nastavenia *Prezývka*.
- *Používateľské meno*, *Skutočné meno*: čo ukazuje `WHOIS`.
- *SASL*: prihlásenie k službám siete skôr, ako sa kamkoľvek vstúpi -- *PLAIN* s *Účtom* (inak prezývkou) a jeho
  heslom, alebo *EXTERNAL* s klientskym *Certifikátom* (súbor PEM s kľúčom, ktorý predkladá aj TLS).
- Heslá *Servera*, *SASL* a *NickServ*: uchovávajú sa v kľúčenke pracovnej plochy, nikdy v súbore. Bez kľúčenky sa
  nič neuchováva a na heslá SASL a NickServ sa klient pýta pri pripájaní k sieti.
- *Automaticky vstúpiť*: kanály, do ktorých klient po pripojení vstúpi, oddelené čiarkou; `#channel key` pre kanál
  s kľúčom.
- *Príkazy*: napíšu sa po pripojení, pred vstupom do kanálov: `/mode me +x; /msg HostServ ON`, oddelené `;`.
- *Identifikovať v NickServ*: po pripojení sa NickServ pošle `IDENTIFY`, pre sieť bez SASL.
- *Pripojiť pri štarte*: pripojí sa, keď Navigator štartuje (so zapnutým nastavením *Pripojiť pri štarte*).

Spojenie, ktoré spadne, sa nadviaže znova po čakaní, ktoré sa zakaždým predlžuje, a do kanálov, v ktorých klient
bol, znova vstúpi. Servera, ktorý dve minúty mlčí, sa klient opýta, či tam je; ak mlčí ďalšie dve minúty, opustí ho
a pripojí sa znova. Čo sa odosiela, odchádza tempom servera, takže dlhé vloženie sa nepovažuje za flood.

*Možnosti > Uložiť pracovnú plochu* uchová okno každej siete a jeho karty: načítanie plochy sa znova pripojí a znova
vstúpi do kanálov.

## Záznamy

Riadky každej karty sa zapisujú do `logs/NETWORK/TAB/YYYY-MM-DD.log` v dátovom adresári zásuvného modulu, ako
obyčajný text po riadkoch -- `12:00:05 <ada> morning all` --, ktorý zobrazí `F3`. Keď sa karta otvorí znova, jej
posledné riadky sa načítajú späť zo záznamov nad riadok *Riadky zo záznamu*. *Záznam každej karty* záznamy vypne.

## DCC

DCC posiela súbory a chaty priamo medzi dvoma klientmi, bez servera.

- Na ponúknutý súbor sa klient opýta s jeho menom a veľkosťou. Prijatý ide do *Adresára sťahovania* -- inak do
  adresára sťahovania pracovnej plochy, inak do `downloads` v dátovom adresári zásuvného modulu --, pod vlastným
  menom, keď tam súbor toho mena už je; keď je tam kratší súbor toho mena, vyžiada si klient jeho zvyšok.
- `/dcc send nick file` alebo *Odoslať cez IRC DCC...* v miestnej ponuke súboru v paneli ponúkne súbor;
  `/dcc send nick` samotné sa opýta, ktorý, a ako prvý ponúkne súbor pod kurzorom panela.
- `/dcc chat nick` alebo ponúknutý a prijatý chat otvorí kartu s názvom `=nick`, kde to, čo sa napíše, ide priamo
  druhej strane.
- *Prenosy* vypisuje každý prenos: prijatý (`<-`) alebo odoslaný (`->`), koľko z neho, ako rýchlo, alebo ako sa
  skončil. `Del` zruší ten pod kurzorom.

Za smerovačom sa k tomuto klientovi musí druhý klient dostať: nastavte *Porty DCC* (`5000-5010`) a presmerujte ich
na tento počítač a *Adresu DCC* na adresu, ktorú vidí vonkajší svet.

## Nastavenia

*Možnosti > Nastavenia > Klient IRC* obsahuje predvolenú *Prezývku* a *Skutočné meno*, *Správu pri odchode*, *Slová
na zvýraznenie* (oddelené čiarkou), ako sa zobrazuje čas každého riadka (*Formát času*, ako `%H:%M`; prázdne pre
žiadny), koľko riadkov každá karta uchováva, a prepínače: *Farby mIRC*, *Zvonček pri zvýraznení*, *Upozorniť pri
zvýraznení*, *Záznam každej karty* a *Pripojiť pri štarte*; a pre DCC *Adresár sťahovania*, *Porty DCC* a *Adresu
DCC*.
