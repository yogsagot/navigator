# Klient IRC

![Okno sítě IRC: karta jejího stavu, karty každého kanálu a každého soukromého rozhovoru, řádky kanálu se seznamem jeho členů vedle a řádek pro psaní](shots/irc-channel.svg)

Klient IRC mluví na IRC tak jako mIRC: okno pro každou síť, v něm karta stavu sítě a po kartě pro každý kanál a
každý *soukromý rozhovor*. Členové kanálu jsou vypsáni vedle jeho řádků a to, co se napíše do řádku dole, se řekne
na zobrazené kartě, nebo se provede, je-li to `/command`.
*Nástroje > Zásuvné moduly > Klient IRC* obsahuje:

| Položka | Co dělá |
|---|---|
| *Připojit...* | Uložená síť, nebo zadaný server (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) s přezdívkou, kterou má klient zabrat |
| *Sítě...* | Uložené sítě: jejich servery, přezdívky, hesla a kanály, do kterých vstupují |
| *Přenosy* | Soubory přijaté a odeslané přes DCC: kolik z každého je hotovo, nebo jak skončil |

Síť, která už je otevřená, se přenese do popředí, místo aby se otevřela znovu. K serveru zadanému bez portu se
klient připojí přes TLS na 6697; `+` před portem si na něm vyžádá TLS a 6697 a 7000 ho mají vždy.

## Okno IRC

Karty jsou na horním řádku: nejprve stav sítě, pak kanály a soukromé rozhovory v pořadí, v jakém se otevřely. Karta,
na které je něco nového, je označena; kanál, ve kterém už klient není, je zobrazen v hranatých závorkách. Řádek pod
kartami je téma kanálu, na kartě stavu server a jeho zpoždění.

| Klávesa | Co dělá |
|---|---|
| `Enter` | Řekne, co je napsáno, nebo provede `/command` |
| `Up`, `Down` | Co bylo na této kartě napsáno dříve |
| `Tab` | Doplní slovo před kurzorem: přezdívku (nejdříve ti, kdo mluvili naposledy; na začátku řádku s `: ` za ní), `#channel` nebo `/command`. Další `Tab` nabídne další |
| `PgUp`, `PgDn` | Posouvá řádky; po posunu nahoru se to, co přichází, počítá vpravo dole |
| `Ctrl+End` | Zpět na nejnovější řádek |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Další karta, předchozí |
| `Alt+1`...`Alt+9` | Karta s tímto číslem |
| `Ctrl+W` | Zavře kartu: z kanálu klient odejde, soukromý rozhovor se zapomene; na kartě stavu se zavře okno |

Každá karta si pamatuje, co v ní bylo napůl napsáno. Nabídka okna *IRC* obsahuje *Vstoupit do kanálu...*,
*Soukromý rozhovor...*, *Přezdívka...*, *Nepřítomen*, *Seznam kanálů*, karty, *Rozhovor s přezdívkou* a *Whois
přezdívky* pro přezdívku pod kurzorem seznamu, *Znovu připojit*, *Odpojit* a *Zavřít*; `Enter` na přezdívce v
seznamu s ní otevře soukromý rozhovor. Zavření připojeného okna se nejprve zeptá, pak opustí síť se zprávou při
odchodu.

Řádek, který nezačíná `/`, se řekne na kartě. Tyto příkazy jsou vlastní příkazy klienta; každý jiný se pošle serveru
tak, jak je napsán (`/knock #channel` je `KNOCK #channel`), a `//text` řekne text i s lomítkem.

| Příkaz | Co dělá |
|---|---|
| `/join #channel [key]` | Vstoupí do kanálu (`#` lze vynechat); několik oddělených čárkami |
| `/part [#channel] [reason]` | Opustí kanál |
| `/msg nick text`, `/query nick [text]` | Řekne něco soukromě; `/query` otevře jeho kartu |
| `/me text` | Akce: *\* me mává* |
| `/notice target text`, `/ctcp nick command` | Oznámení (notice), dotaz CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Změní přezdívku |
| `/topic [text]` | Zobrazí nebo nastaví téma kanálu |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Vykopnutí, ban (z přezdívky se stane `nick!*@*`), obojí |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Dá nebo vezme `@` a `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Režimy; pozvánka |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kdo kdo je; kdo je v kanálu; kanály serveru |
| `/away [text]`, `/back` | Nepřítomnost se zprávou a návrat |
| `/dcc send nick [file]`, `/dcc chat nick` | Odeslání souboru, nabídka chatu (viz *DCC* níže) |
| `/clear`, `/close` | Vyprázdní kartu (zde, ne její záznam); zavře ji |
| `/quit [reason]` | Opustí síť; okno zůstane |
| `/raw line` | Pošle řádek serveru tak, jak je |

Tučné písmo a barvy poslané ostatními se zobrazují tak, jak je zobrazuje mIRC (nastavení *Barvy mIRC* je vypne).
Chcete-li je poslat, napište `%B` pro tučné, `%C` a číslo barvy pro barvu (`%C4red`), `%I` kurzívu, `%U`
podtržení, `%R` inverzi, `%O` pro ukončení všech a `%%` pro znak procenta: `Ctrl+B` a `Ctrl+K` jsou vlastní klávesy
Navigatoru.

Řádek, který jmenuje vaši přezdívku nebo jedno ze *Slov ke zvýraznění*, je zvýraznění: tak se i vykreslí, jeho
karta se označí, zazní zvonek terminálu, a když terminál není v popředí, oznámí to upozornění plochy. Soukromá
zpráva se počítá jako zvýraznění.

## Sítě

*Sítě...* vypisuje uložené sítě, uchovávané v `networks.toml` v datovém adresáři zásuvného modulu
(`~/.local/share/navigator/plugin-data/irc/`). *Přidat...* a *Upravit...* otevřou jednu síť:

- *Servery*: zkoušejí se postupně, oddělené čárkou, zapsané tak, jak je přijímá *Připojit...*.
- *Přezdívka* a *Náhradní přezdívky*: zabíraná přezdívka a ty, které se zkoušejí, když je obsazená (pak přezdívka s
  přidaným `_`). Je-li pole prázdné, přezdívka je z nastavení *Přezdívka*.
- *Uživatelské jméno*, *Skutečné jméno*: co ukazuje `WHOIS`.
- *SASL*: přihlášení ke službám sítě dříve, než se kamkoli vstoupí -- *PLAIN* s *Účtem* (jinak přezdívkou) a jeho
  heslem, nebo *EXTERNAL* s klientským *Certifikátem* (soubor PEM s klíčem, který předkládá i TLS).
- Hesla *Serveru*, *SASL* a *NickServ*: uchovávají se v klíčence plochy, nikdy v souboru. Bez klíčenky se nic
  neuchovává a na hesla SASL a NickServ se klient ptá při připojení k síti.
- *Automaticky vstoupit*: kanály, do kterých klient po připojení vstoupí, oddělené čárkou; `#channel key` pro kanál
  s klíčem.
- *Příkazy*: napíšou se po připojení, před vstupem do kanálů: `/mode me +x; /msg HostServ ON`, oddělené `;`.
- *Identifikovat u NickServ*: po připojení se NickServ pošle `IDENTIFY`, pro síť bez SASL.
- *Připojit při startu*: připojí se, když Navigator startuje (se zapnutým nastavením *Připojit při startu*).

Spojení, které spadne, se naváže znovu po čekání, které se pokaždé prodlužuje, a do kanálů, ve kterých klient byl,
znovu vstoupí. Serveru, který dvě minuty mlčí, se klient zeptá, zda tam je; mlčí-li další dvě minuty, opustí ho a
připojí se znovu. Co se odesílá, odchází tempem serveru, takže dlouhé vložení se nepovažuje za flood.

*Volby > Uložit plochu* uchová okno každé sítě a jeho karty: načtení plochy se znovu připojí a znovu vstoupí do
kanálů.

## Záznamy

Řádky každé karty se zapisují do `logs/NETWORK/TAB/YYYY-MM-DD.log` v datovém adresáři zásuvného modulu, jako prostý
text po řádcích -- `12:00:05 <ada> morning all` --, který zobrazí `F3`. Když se karta otevře znovu, její poslední
řádky se načtou zpět ze záznamů nad řádek *Řádky ze záznamu*. *Záznam každé karty* záznamy vypne.

## DCC

DCC posílá soubory a chaty přímo mezi dvěma klienty, bez serveru.

- Na nabídnutý soubor se klient zeptá s jeho jménem a velikostí. Přijatý jde do *Adresáře stahování* -- jinak do
  adresáře stahování plochy, jinak do `downloads` v datovém adresáři zásuvného modulu --, pod vlastním jménem, když
  tam soubor toho jména už je; když tam je kratší soubor toho jména, vyžádá si klient jeho zbytek.
- `/dcc send nick file` nebo *Odeslat přes IRC DCC...* v místní nabídce souboru v panelu nabídne soubor;
  `/dcc send nick` samotné se zeptá, který, a jako první nabídne soubor pod kurzorem panelu.
- `/dcc chat nick` nebo nabídnutý a přijatý chat otevře kartu s názvem `=nick`, kde to, co se napíše, jde přímo
  protějšku.
- *Přenosy* vypisují každý přenos: přijatý (`<-`) nebo odeslaný (`->`), kolik z něj, jak rychle, nebo jak skončil.
  `Del` zruší ten pod kurzorem.

Za routerem se k tomuto klientovi musí druhý klient dostat: nastavte *Porty DCC* (`5000-5010`) a přesměrujte je na
tento počítač a *Adresu DCC* na adresu, kterou vidí okolní svět.

## Nastavení

*Volby > Nastavení > Klient IRC* obsahuje výchozí *Přezdívku* a *Skutečné jméno*, *Zprávu při odchodu*, *Slova ke
zvýraznění* (oddělená čárkou), jak se zobrazuje čas každého řádku (*Formát času*, jako `%H:%M`; prázdné pro žádný),
kolik řádků každá karta uchovává, a přepínače: *Barvy mIRC*, *Zvonek při zvýraznění*, *Upozornit při zvýraznění*,
*Záznam každé karty* a *Připojit při startu*; a pro DCC *Adresář stahování*, *Porty DCC* a *Adresu DCC*.
