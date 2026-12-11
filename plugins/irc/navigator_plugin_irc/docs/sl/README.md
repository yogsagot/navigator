# Odjemalec IRC

![Okno omrežja IRC: zavihek za njegovo stanje, za vsak kanal in za vsak zasebni pogovor, vrstice kanala z njegovimi člani ob strani in vrstica, v katero se piše](shots/irc-channel.svg)

Odjemalec IRC govori IRC tako kot mIRC: okno za vsako omrežje, z zavihkom za stanje omrežja in po enim za vsak kanal
in vsak zasebni pogovor. Člani kanala so našteti ob njegovih vrsticah, kar je vpisano v vrstico na dnu, pa se izreče
v prikazanem zavihku ali izvede, če je to `/command`. *Orodja > Vtičniki > Odjemalec IRC* vsebuje:

| Vnos | Kaj naredi |
|---|---|
| *Poveži...* | Shranjeno omrežje ali vpisan server (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) z vzdevkom, ki naj se uporabi |
| *Omrežja...* | Shranjena omrežja: njihovi serverji, vzdevki, gesla in kanali, ki se jim pridružijo |
| *Prenosi* | Datoteke, prejete in poslane prek DCC, kako daleč je katera ali kako se je končala |

Omrežje, ki je že odprto, se prikaže v ospredju, namesto da bi se odprlo znova. Server, vpisan brez vrat, se doseže s
TLS na 6697; `+` pred vrati zahteva TLS na njih, vrata 6697 in 7000 pa ga imajo vedno.

## Okno IRC

Zavihki so v zgornji vrstici: najprej stanje omrežja, nato kanali in zasebni pogovori v vrstnem redu, v katerem so
se odprli. Zavihek, v katerem je kaj novega, je označen; kanal, v katerem odjemalca ni več, je prikazan v oglatih
oklepajih. Vrstica pod zavihki je tema kanala, v stanju pa server in njegova zakasnitev.

| Tipka | Kaj naredi |
|---|---|
| `Enter` | Izreče vpisano ali izvede `/command` |
| `Up`, `Down` | Kar je bilo prej vpisano v ta zavihek |
| `Tab` | Dopolni besedo pred kazalko: vzdevek (tisti, ki so govorili zadnji, najprej; na začetku vrstice mu sledi `: `), `#channel` ali `/command`. Ponovni `Tab` ponudi naslednje |
| `PgUp`, `PgDn` | Pomika vrstice; ko je pomaknjeno navzgor, se to, kar prispe, šteje spodaj desno |
| `Ctrl+End` | Nazaj na najnovejšo vrstico |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Naslednji zavihek, prejšnji |
| `Alt+1`...`Alt+9` | Zavihek s to številko |
| `Ctrl+W` | Zapre zavihek: kanal se zapusti, zasebni pogovor pozabi; v stanju se zapre okno |

Vsak zavihek ohrani, kar je bilo v njem napol vpisano. Meni okna *IRC* ima *Pridruži se...*, *Odpri zasebni
pogovor...*, *Vzdevek...*, *Odsoten*, *Seznam kanalov*, zavihke, *Govori z vzdevkom* in *Whois vzdevka* za vzdevek
pod kazalko seznama, *Znova poveži*, *Prekini povezavo* in *Zapri*; `Enter` na vzdevku v seznamu odpre zasebni
pogovor z njim. Zapiranje povezanega okna najprej vpraša, nato zapusti omrežje s sporočilom ob izhodu.

Vrstica, ki se ne začne z `/`, se izreče v zavihek. Ti ukazi so odjemalčevi lastni; vsak drug se pošlje serverju
tak, kot je vpisan (`/knock #channel` je `KNOCK #channel`), `//text` pa izreče besedilo skupaj s poševnico.

| Ukaz | Kaj naredi |
|---|---|
| `/join #channel [key]` | Pridruži se kanalu (`#` je mogoče izpustiti); več z vejicami |
| `/part [#channel] [reason]` | Zapusti kanal |
| `/msg nick text`, `/query nick [text]` | Pove nekaj zasebno; `/query` odpre njegov zavihek |
| `/me text` | Dejanje: *\* me pomaha* |
| `/notice target text`, `/ctcp nick command` | Obvestilo, poizvedba CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Zamenja vzdevek |
| `/topic [text]` | Prikaže ali nastavi temo kanala |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Izžene, prepove (vzdevek postane `nick!*@*`), oboje |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Podeli ali odvzame `@` in `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Načini; povabilo |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kdo je kdo; kdo je v kanalu; kanali serverja |
| `/away [text]`, `/back` | Odsoten s sporočilom, in nazaj |
| `/dcc send nick [file]`, `/dcc chat nick` | Pošlje datoteko, ponudi klepet (glej *DCC* spodaj) |
| `/clear`, `/close` | Izprazni zavihek (tu, ne njegovega dnevnika); ga zapre |
| `/quit [reason]` | Zapusti omrežje; okno ostane |
| `/raw line` | Pošlje vrstico serverju takšno, kot je |

Krepko pisavo in barve, ki jih pošiljajo drugi, prikaže tako kot mIRC (nastavitev *Pokaži mIRC barve* jih izklopi).
Če jih želite pošiljati, vpišite `%B` za krepko, `%C` in številko barve za barvo (`%C4red`), `%I` ležeče, `%U`
podčrtano, `%R` obrnjeno, `%O` za konec vseh in `%%` za znak za odstotek: `Ctrl+B` in `Ctrl+K` sta Navigatorjevi
lastni tipki.

Vrstica, ki omenja vzdevek ali katero od *Besede za poudarjanje*, je poudarek: tako se pobarva, njen zavihek se
označi, zazvoni zvonec terminala, in ko terminal ni v ospredju, o njej sporoči obvestilo namizja. Zasebno sporočilo
šteje za poudarek.

## Omrežja

*Omrežja...* našteje shranjena omrežja, v `networks.toml` v podatkovni mapi vtičnika
(`~/.local/share/navigator/plugin-data/irc/`). *Dodaj...* in *Uredi...* odpreta eno omrežje:

- *Serverji*: poskušajo se po vrsti, ločeni z vejico, zapisani tako, kot jih sprejme *Poveži...*.
- *Vzdevek* in *Nadomestni vzdevki*: vzdevek, ki se uporabi, in tisti, ki se poskusijo, ko je zaseden (nato vzdevek
  z dodanim `_`). Če je prazno, je vzdevek iz nastavitve *Vzdevek*.
- *Uporabniško ime*, *Pravo ime*: kar prikaže `WHOIS`.
- *SASL*: prijava v storitve omrežja, preden se pridruži čemur koli -- *PLAIN* z *Račun* (sicer z vzdevkom) in
  njegovim geslom ali *EXTERNAL* z odjemalčevim *Potrdilo* (datoteka PEM s ključem, ki jo predloži tudi TLS).
- *Geslo serverja*, *SASL geslo* in *NickServ geslo*: hranijo se v namiznem obesku za ključe, nikoli v datoteki.
  Brez obeska za ključe se nič ne hrani, za gesli SASL in NickServ pa se vpraša ob povezovanju z omrežjem.
- *Samodejno pridruži*: kanali, ki se jim pridruži po povezavi, ločeni z vejico; `#channel key` za kanal s ključem.
- *Ukazi*: vpišejo se po povezavi, pred pridruževanjem: `/mode me +x; /msg HostServ ON`, z `;` vmes.
- *Identificiraj se pri NickServ*: po povezavi se NickServu pošlje `IDENTIFY`, za omrežje brez SASL.
- *Poveži ob zagonu*: poveže se, ko se Navigator zažene (ob vklopljeni nastavitvi *Poveži ob zagonu*).

Povezava, ki se prekine, se znova vzpostavi po čakanju, ki se vsakič podaljša, kanalom, ki jim je bil pridružen, pa
se znova pridruži. Server, ki dve minuti molči, se vpraša, ali je tam; če molči še dve minuti, se ga zapusti in znova
poveže. Kar se pošilja, gre ven v tempu serverja, zato dolgo lepljenje ne velja za poplavljanje.

*Možnosti > Shrani namizje* ohrani okno vsakega omrežja in njegove zavihke: nalaganje namizja se znova poveže in
znova pridruži kanalom.

## Dnevniki

Vrstice vsakega zavihka se zapisujejo v `logs/NETWORK/TAB/YYYY-MM-DD.log` v podatkovni mapi vtičnika kot navadno
besedilo, vrstico za vrstico -- `12:00:05 <ada> morning all` --, ki ga prikaže `F3`. Ko se zavihek znova odpre, se
njegove zadnje vrstice preberejo nazaj iz njegovih dnevnikov, nad vrstico *Vrstice iz dnevnika*. *Dnevnik za vsak
zavihek* izklopi dnevnike.

## DCC

DCC pošilja datoteke in klepete neposredno med dvema odjemalcema, brez serverja.

- Za ponujeno datoteko se vpraša, z njenim imenom in velikostjo. Sprejeta gre v *Mapa za prenose* -- sicer v mapo za
  prenose namizja, sicer v `downloads` v podatkovni mapi vtičnika --, pod drugim imenom, če datoteka s tem imenom že
  obstaja; če je tam krajša datoteka s tem imenom, se zahteva njen preostanek.
- `/dcc send nick file` ali *Pošlji prek IRC DCC...* v meniju desnega klika na datoteki v plošči ponudi datoteko;
  samo `/dcc send nick` vpraša katero, najprej pa ponudi datoteko pod kazalko plošče.
- `/dcc chat nick` ali ponujen in sprejet klepet odpre zavihek z imenom `=nick`, kjer gre vpisano naravnost
  sogovorniku.
- *Prenosi* našteje vsak prenos: prejet (`<-`) ali poslan (`->`), koliko ga je opravljenega, kako hitro ali kako se
  je končal. `Del` prekliče tistega pod kazalko.

Za usmerjevalnikom mora drugi odjemalec doseči tega: nastavite *DCC vrata* (`5000-5010`) in jih posredujte na ta
računalnik, *DCC naslov* pa na naslov, ki ga vidi zunanji svet.

## Nastavitve

*Možnosti > Nastavitve > Odjemalec IRC* vsebuje privzeti *Vzdevek* in *Pravo ime*, *Sporočilo ob izhodu*, *Besede za
poudarjanje* (ločene z vejico), kako se prikaže čas vsake vrstice (*Oblika časa*, kot `%H:%M`; prazno za nič), koliko
vrstic hrani vsak zavihek, in stikala: *Pokaži mIRC barve*, *Zvon ob poudarku*, *Obvesti ob poudarku*, *Dnevnik za
vsak zavihek* in *Poveži ob zagonu*; ter DCC-jeve *Mapa za prenose*, *DCC vrata* in *DCC naslov*.
