# IRC klijent

![Prozor IRC mreže: kartica za njezino stanje, za svaki kanal i za svaki privatni razgovor, redci kanala s njegovim članovima pokraj njih i redak u koji se piše](shots/irc-channel.svg)

IRC klijent govori IRC kao što to čini mIRC: prozor za svaku mrežu, s karticom za stanje mreže i po jednom za svaki
kanal i svaki privatni razgovor. Članovi kanala navedeni su pokraj njegovih redaka, a ono što se upiše u redak na dnu
izgovara se u prikazanoj kartici ili se izvršava ako je to `/command`. *Alati > Dodaci > IRC klijent* sadrži:

| Stavka | Što radi |
|---|---|
| *Poveži se...* | Spremljena mreža ili upisani server (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) s nadimkom koji će se uzeti |
| *Mreže...* | Spremljene mreže: njihovi serveri, nadimci, lozinke i kanali kojima se pridružuju |
| *Prijenosi* | Datoteke primljene i poslane DCC-om, dokle je koja stigla ili kako je završila |

Mreža koja je već otvorena dovodi se naprijed umjesto da se ponovno otvori. Server upisan bez porta doseže se s TLS-om
na 6697; `+` ispred porta traži TLS na njemu, a 6697 i 7000 ga uvijek imaju.

## IRC prozor

Kartice su u gornjem retku: najprije stanje mreže, zatim kanali i privatni razgovori redom kojim su otvoreni. Kartica
u kojoj ima nešto novo označena je; kanal u kojem klijent više nije prikazan je u uglatim zagradama. Redak ispod
kartica je tema kanala, a u stanju server i njegovo kašnjenje.

| Tipka | Što radi |
|---|---|
| `Enter` | Izgovara upisano ili izvršava `/command` |
| `Up`, `Down` | Ono što je prije upisano u ovoj kartici |
| `Tab` | Dovršava riječ ispred kursora: nadimak (oni koji su posljednji govorili prvi; na početku retka slijedi `: `), `#channel` ili `/command`. Ponovni `Tab` nudi sljedeće |
| `PgUp`, `PgDn` | Pomiče retke; kad je pomaknuto gore, ono što stiže broji se dolje desno |
| `Ctrl+End` | Natrag na najnoviji redak |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Sljedeća kartica, prethodna |
| `Alt+1`...`Alt+9` | Kartica s tim brojem |
| `Ctrl+W` | Zatvara karticu: kanal se napušta, privatni razgovor zaboravlja; u stanju se zatvara prozor |

Svaka kartica čuva ono što je u njoj napola upisano. Izbornik prozora *IRC* ima *Pridruži se...*, *Otvori privatni
razgovor...*, *Nadimak...*, *Odsutan*, *Popis kanala*, kartice, *Razgovor s nadimkom* i *Whois nadimka* za nadimak pod
kursorom popisa, *Poveži se opet*, *Prekini vezu* i *Zatvori*; `Enter` na nadimku u popisu otvara privatni razgovor s
njim. Zatvaranje povezanog prozora najprije pita, a zatim napušta mrežu s porukom pri izlasku.

Redak koji ne počinje s `/` izgovara se kartici. Ove su naredbe klijentove vlastite; svaka druga šalje se serveru
onako kako je upisana (`/knock #channel` je `KNOCK #channel`), a `//text` izgovara tekst zajedno s kosom crtom.

| Naredba | Što radi |
|---|---|
| `/join #channel [key]` | Pridružuje se kanalu (`#` se može izostaviti); više njih zarezima |
| `/part [#channel] [reason]` | Napušta kanal |
| `/msg nick text`, `/query nick [text]` | Kaže nešto privatno; `/query` otvara njegovu karticu |
| `/me text` | Radnja: *\* me maše* |
| `/notice target text`, `/ctcp nick command` | Obavijest, CTCP upit (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Mijenja nadimak |
| `/topic [text]` | Prikazuje ili postavlja temu kanala |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Izbacuje, zabranjuje (nadimak postaje `nick!*@*`), oboje |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Daje ili oduzima `@` i `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Načini; poziv |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Tko je netko; tko je u kanalu; kanali servera |
| `/away [text]`, `/back` | Odsutan s porukom, i natrag |
| `/dcc send nick [file]`, `/dcc chat nick` | Šalje datoteku, nudi razgovor (vidi *DCC* niže) |
| `/clear`, `/close` | Prazni karticu (ovdje, ne njezin dnevnik); zatvara je |
| `/quit [reason]` | Napušta mrežu; prozor ostaje |
| `/raw line` | Šalje redak serveru onakav kakav jest |

Podebljanje i boje koje šalju drugi prikazuju se onako kako ih prikazuje mIRC (postavka *Prikaži mIRC boje* ih
isključuje). Da biste ih slali, upišite `%B` za podebljano, `%C` i broj boje za boju (`%C4red`), `%I` kurziv, `%U`
podcrtano, `%R` obrnuto, `%O` za završetak svih njih i `%%` za znak postotka: `Ctrl+B` i `Ctrl+K` su Navigatorove
vlastite tipke.

Redak koji spominje nadimak ili neku od *Riječi za isticanje* jest isticanje: oboji se tako, njegova kartica se
označi, zazvoni zvono terminala, a dok terminal nije u prednjem planu, o njemu javlja obavijest radne površine.
Privatna poruka računa se kao isticanje.

## Mreže

*Mreže...* navodi spremljene mreže, u `networks.toml` u podatkovnoj mapi dodatka
(`~/.local/share/navigator/plugin-data/irc/`). *Dodaj...* i *Uredi...* otvaraju jednu mrežu:

- *Serveri*: pokušavaju se redom, odvojeni zarezom, napisani onako kako ih prima *Poveži se...*.
- *Nadimak* i *Rezervni nadimci*: nadimak koji se uzima i oni koji se pokušavaju kad je zauzet (zatim nadimak s
  dodanim `_`). Ako je prazno, nadimak je iz postavke *Nadimak*.
- *Korisničko ime*, *Pravo ime*: ono što prikazuje `WHOIS`.
- *SASL*: prijava u usluge mreže prije pridruživanja bilo čemu -- *PLAIN* s *Račun* (inače nadimkom) i njegovom
  lozinkom, ili *EXTERNAL* s klijentovim *Certifikat* (PEM datoteka s ključem, koju predočava i TLS).
- *Lozinka servera*, *SASL lozinka* i *NickServ lozinka*: čuvaju se u privjesku ključeva radne površine, nikad u
  datoteci. Bez privjeska ključeva ništa se ne čuva, a SASL i NickServ lozinke traže se pri povezivanju s mrežom.
- *Automatski pridruži*: kanali kojima se pridružuje nakon povezivanja, odvojeni zarezom; `#channel key` za kanal s
  ključem.
- *Naredbe*: upisuju se nakon povezivanja, prije pridruživanja: `/mode me +x; /msg HostServ ON`, s `;` između.
- *Identificiraj se kod NickServa*: nakon povezivanja NickServu se šalje `IDENTIFY`, za mrežu bez SASL-a.
- *Poveži se pri pokretanju*: povezuje se kad se Navigator pokrene (uz uključenu postavku *Poveži se pri
  pokretanju*).

Veza koja pukne uspostavlja se ponovno, nakon čekanja koje se svaki put produljuje, a kanalima kojima se bilo
pridruženo ponovno se pridružuje. Server koji šuti dvije minute pita se je li tu; šuti li još dvije minute, napušta se
i ponovno se povezuje. Ono što se šalje izlazi tempom servera, pa se dugačko lijepljenje ne smatra preplavljivanjem.

*Mogućnosti > Spremi radnu površinu* čuva prozor svake mreže i njegove kartice: učitavanje radne površine ponovno se
povezuje i ponovno pridružuje kanalima.

## Dnevnici

Redci svake kartice zapisuju se u `logs/NETWORK/TAB/YYYY-MM-DD.log` u podatkovnoj mapi dodatka, kao običan tekst,
redak po redak -- `12:00:05 <ada> morning all` --, koji prikazuje `F3`. Kad se kartica ponovno otvori, njezini
posljednji redci čitaju se natrag iz njezinih dnevnika, iznad retka *Redci iz dnevnika*. *Dnevnik svake kartice*
isključuje dnevnike.

## DCC

DCC šalje datoteke, i razgovore, izravno između dvaju klijenata, bez servera.

- Za ponuđenu datoteku pita se, uz njezino ime i veličinu. Prihvaćena odlazi u *Mapa za preuzimanja* -- inače u mapu
  preuzimanja radne površine, inače u `downloads` u podatkovnoj mapi dodatka --, pod drugim imenom ako datoteka tog
  imena već postoji; ako je ondje kraća datoteka tog imena, traži se njezin ostatak.
- `/dcc send nick file` ili *Pošalji putem IRC DCC-a...* u izborniku desnog klika na datoteci u ploči nudi datoteku;
  sam `/dcc send nick` pita koju, a najprije nudi datoteku pod kursorom ploče.
- `/dcc chat nick` ili ponuđeni i prihvaćeni razgovor otvara karticu nazvanu `=nick`, gdje upisano ide izravno
  sugovorniku.
- *Prijenosi* navodi svaki prijenos: primljen (`<-`) ili poslan (`->`), koliko ga je gotovo, kojom brzinom ili kako
  je završio. `Del` otkazuje onaj pod kursorom.

Iza usmjerivača drugi klijent mora doseći ovaj: postavite *DCC portovi* (`5000-5010`) i proslijedite ih na ovo
računalo, a *DCC adresa* na adresu koju vidi vanjski svijet.

## Postavke

*Mogućnosti > Postavke > IRC klijent* sadrži zadani *Nadimak* i *Pravo ime*, *Poruka pri izlasku*, *Riječi za
isticanje* (odvojene zarezom), kako se prikazuje vrijeme svakog retka (*Format vremena*, kao `%H:%M`; prazno za
nikakvo), koliko redaka čuva svaka kartica i prekidače: *Prikaži mIRC boje*, *Zvono pri isticanju*, *Obavijest pri
isticanju*, *Dnevnik svake kartice* i *Poveži se pri pokretanju*; te DCC-ove *Mapa za preuzimanja*, *DCC portovi* i
*DCC adresa*.
