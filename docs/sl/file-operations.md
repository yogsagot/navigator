# Datotečna opravila

Kopiranje, premikanje, povezovanje, razdeljevanje in kodiranje delujejo na izboru: označenih datotekah aktivne plošče
ali datoteki pod kazalcem, kadar ni nič označeno. Večina jih se odpre na mapi druge plošče kot mestu, kamor se
postavi rezultat.

## Kopiranje in premikanje

`F5` kopira izbor, `F6` pa ga preimenuje ali premakne. Obe odpreta isto pogovorno okno: vrstico, ki pove, kam, načine
kopiranja in štiri možnosti.

![Pogovorno okno Kopiraj: kam kopirati, kaj storiti z datotekami, ki že obstajajo, in štiri možnosti](shots/copy.svg)

### Kam

Kaj se zgodi, določa to, kar vpišete v vrstico:

| Vpišete | Kaj to pomeni |
|---|---|
| Mapo, ki obstaja, ali ime, ki se konča z `/` | Datoteke gredo v to mapo |
| Ime z `*` ali `?` | Vsaka datoteka se tja, kamor gre, preimenuje po tej maski |
| Kakršno koli drugo ime, ko je izbrana ena datoteka | Novo ime datoteke |
| Kakršno koli drugo ime, ko je izbranih več datotek | Mapa, ki se ustvari in vanjo kopira |

Maska se uporabi za ime in končnico posebej: `*.bak` vsaki datoteki da končnico `bak`. Maska brez pike zajame celotno
ime, zato `*` ohrani vsako ime, kot je.

`F10` ali gumb *Drevo* izbere mapo iz drevesa. `Down` v vrstici odpre zgodovino mest, kamor ste kopirali prej.

### Kaj storiti z datotekami, ki že obstajajo

| Način | Kaj naredi |
|---|---|
| *Prepiši vse obstoječe datoteke* | Zamenja jih brez vprašanja |
| *Dodaj k vsem obstoječim datotekam* | Doda vsako datoteko na konec tiste, ki je že tam |
| *Vprašaj za prepis* | Vpraša za vsako posebej. Odgovor je mogoče uveljaviti za vse preostale |
| *Preskoči vse obstoječe datoteke* | Pusti jih pri miru in kopira druge |
| *Osveži stare datoteke* | Zamenja datoteko samo, kadar je kopirana novejša |

Kadar vpraša, vam *Preimenuj* omogoči, da kopiji daste drugo ime.

### Možnosti

- *Preveri prost prostor* ustavi pred kopiranjem, kadar je na cilju premalo prostora.
- *Ohrani atribute* ohrani dovoljenja, lastnika in čase na kopijah. Kar ni bilo mogoče ohraniti, je sporočeno; samo
  kopiranje vseeno uspe.
- *Sledi povezavam* kopira, na kar kaže povezava, ne same povezave.
- *Izbriši izvore* izbriše izvirnike, ko so kopirani, zato je kopiranje premik.

Način in možnosti se ohranijo, dokler ne zapustite Navigatorja.

### Med delovanjem

Okno napredka prikazuje hitrost in preostali čas. *Ozadje* pošlje kopiranje stran, da lahko delate naprej: v menijski
vrstici se pojavi odstotek, klik nanj pa vrne okno. Če ima kopiranje vprašanje, medtem ko je stran, odstotek prikaže
`?` in počaka na vas. *Ustavi* vpraša, preden opusti kopiranje.

Datoteke, ki so bile kopirane, izgubijo oznake; preskočene datoteke jih obdržijo.

`Ctrl+Z` kopiranje prekliče; glejte [Razveljavi](#razveljavi).

## Ustvarjanje mape

`F7` ustvari mapo v aktivni plošči. Vpišite pot, kot je `a/b/c`, da se ustvarijo vse mape na poti, ali več imen,
ločenih z `;`, da se ustvari več map.

![Pogovorno okno Ustvari mapo z vrstico za ime](shots/make-directory.svg)

## Hitro preimenovanje

`Shift+F6` ali *Datoteka > Orodja za preimenovanje > Hitro preimenovanje* v majhnem oknu vpraša za novo ime datoteke
pod kazalcem. Preimenuje eno datoteko tam, kjer je; za premik datoteke ali preimenovanje več datotek po maski
uporabite `F6`.

## Množično preimenovanje

`Alt+A` ali *Datoteka > Orodja za preimenovanje > Množično preimenovanje* preimenuje označene datoteke po enem vzorcu.
Seznam v spodnji polovici prikaže vsako novo ime, preden se karkoli naredi, vrstica pod njim pa pove, kaj je narobe,
kadar imena ni mogoče uporabiti: prazno ime, ime z `/`, dve datoteki z istim imenom ali ime, ki je že zasedeno.

![Pogovorno okno Množično preimenovanje: maske, iskanje in zamenjava, možnosti, števec ter seznam starih in novih imen](shots/multi-rename.svg)

Novo ime nastane v treh korakih.

**Maske.** *Maska imena* sestavi ime, *Maska končnice* pa končnico. Besedilo se vzame, kot je, nadomestni znak v
oglatih oklepajih pa se zamenja:

| Nadomestni znak | Pomen |
|---|---|
| `[N]` | Staro ime brez končnice |
| `[N3]` | Njegov tretji znak |
| `[N2-5]` | Njegovi znaki od drugega do petega |
| `[N2-]` | Od drugega znaka naprej |
| `[N2,4]` | Štirje znaki od drugega |
| `[N-3-]` | Zadnji trije znaki |
| `[E]` | Stara končnica, rezana na enake načine |
| `[P]` | Ime mape, v kateri je datoteka, rezano na enake načine |
| `[C]` | Števec, iz *Števec*, *Korak* in *Števke* |
| `[C10+5:3]` | Števec, ki se začne pri 10, se povečuje za 5 in ima tri števke: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Datum in čas spremembe datoteke |
| `[[]` `[]]` | Znaka `[` in `]` |

Prazna maska končnice pusti ime brez pike.

**Iskanje in zamenjava.** *Išči* in *Zamenjaj z* delujeta na celotnem imenu, ki so ga naredile maske.

- *Regularni izraz* vzame iskanje kot regularni izraz; zamenjava lahko nato uporabi `\1` za skupino.
- *Razlikuj velikost črk* loči velike črke od malih.
- *Samo prvo ujemanje* zamenja eno ujemanje v vsakem imenu, ne vseh.

**Velikost črk.** *Nespremenjeno*, *male*, *VELIKE*, *Besede Velike* ali *Samo prva*.

*Počisti imena* popravi imena pred temi tremi koraki: bajti, ki niso UTF-8, se preberejo v izbrani *Kodni strani*,
kontrolni znaki postanejo `_`, imena v isti mapi, ki se razlikujejo samo po velikosti črk, pa se oštevilčijo.

Datoteka, katere ime ostane enako, se pusti pri miru. Imena, ki si jih datoteke izmenjajo, `a` v `b` in `b` v `a`, se
preimenujejo pravilno.

### Imena, ki jih je treba počistiti

*Datoteka > Orodja za preimenovanje > Izberi slaba imena* označi vsako datoteko v plošči, katere ime bi *Počisti
imena* spremenilo: ime, ki ni veljaven UTF-8, ime, zapisano v razstavljeni obliki Unicode, ime s kontrolnim znakom in
imena, ki se od drugega razlikujejo samo po veliki začetnici. `Alt+A` z odkljukanim *Počisti imena* jih nato
preimenuje.

## Brisanje

`F8` ali `Del` s prazno ukazno vrstico izbriše izbor, potem ko vpraša. `Shift+F8`, `Shift+Del` ali *Datoteka >
Izbriši eno datoteko* izbriše datoteko pod kazalcem, ne glede na to, kaj je označeno.

![Pogovorno okno Izbriši, ki vpraša, ali naj se datoteka izbriše, z možnostjo Rekurzivno brisanje](shots/erase.svg)

- *Rekurzivno brisanje* izbriše mape z vsem, kar je v njih, ne da bi vprašalo za vsako posebej.
- *Premakni v koš* je prikazano, kadar je v uporabi [Koš](drives.md#koš). Če ni odkljukano, se datoteke
  izbrišejo za vedno.

Brez možnosti *Rekurzivno brisanje* vas vpraša za mapo, ki ni prazna, in za datoteke, v katere ne smete pisati;
na vsako vprašanje je mogoče odgovoriti za vse preostale. Katera vprašanja se sploh zastavijo, določa stran
[Potrditve](settings.md#potrditve) v nastavitvah.

Dolgo brisanje je mogoče poslati v ozadje, tako kot kopiranje.

## Razveljavi

`Ctrl+Z` ali *Datoteka > Razveljavi dejanje z datotekami* prekliče zadnje datotečno opravilo, ponovni pritisk pa
tistega pred njim, do petdeset. Pove, kaj bo storil, in prej vpraša.

| Opravilo | Kaj stori Razveljavi |
|---|---|
| Kopiranje, `F5` ali prilepi | Odstrani, kar je naredilo kopiranje, a samo datoteke, ki jih od takrat nič ni spremenilo: na disku v koš, drugje za vedno |
| Premik, `F6` ali izreži in prilepi | Datoteke premakne nazaj |
| Preimenovanje, `F6`, `Alt+F6`, `Shift+F6` ali `Alt+A` | Vrne stara imena |
| Brisanje v [Koš](drives.md#koš) | Obnovi datoteke iz koša |
| Nova mapa s `F7` | Odstrani jo, če je še prazna |

Datoteka, ki jo je kopiranje ali premik zamenjal, je izgubljena za vedno, vprašanje pa pove, koliko jih je bilo.
Brisanja za vedno, atributov in povezav ni mogoče preklicati, prav tako ne kopiranja ali premika v arhiv ali iz
njega. Seznam opravil traja, dokler Navigator ne konča, in si ga delijo vsa okna upravitelja datotek. Medtem ko je
v ukazni vrstici besedilo, je `Ctrl+Z` prepuščen ukazni vrstici.

## Atributi datotek

`Alt+E` spremeni atribute izbora. Uveljavi se samo to, kar spremenite, zato datoteke, ki se razlikujejo v drugih
stvareh, obdržijo svoje razlike. *Rekurzivno* uveljavi spremembo tudi na vsem znotraj map.

![Pogovorno okno Atributi datoteke na strani Način: biti dovoljenj, osmiški način, uporabnik, skupina in datum](shots/file-attributes.svg)

- *Način* ima dovoljenja: mrežo branja, pisanja in izvajanja za lastnika, skupino in druge, enako kot osmiško število,
  lastnika in skupino ter datum in čas. V mreži `R`, `W` in `X` odkljukajo celotno vrstico.
- *ACL* navaja vnose nadzornega seznama dostopa poleg načina ter jih dodaja, ureja in odstranjuje.
- *Xattrs* navaja razširjene atribute.
- *Zastavice* imajo zastavice datotečnega sistema, na primer nespremenljivo in samo dodajanje.

Polje, ki prikazuje `?`, pomeni, da se datoteke tam razlikujejo; pustite ga pri miru, da vsaka datoteka ostane,
kakršna je.

### Vnosi ACL

*Dodaj* in *Uredi* na strani *ACL* odpreta en vnos. *Vrsta* pove, ali poimenuje uporabnika ali skupino, *Ime* izbere
katerega, *Dovoljenja* pa so *Branje*, *Pisanje* in *Izvaj.*. *Privzeto, za nove datoteke* naredi vnos za privzeti
vnos mape: kar se naredi znotraj mape, ga podeduje.

### Razširjeni atributi

*Dodaj* in *Uredi* na strani *Xattrs* odpreta en atribut, njegovo *Ime* in *Vrednost*. Vrednost je besedilo ali `0x`,
ki mu sledijo šestnajstiške števke, ali `0s`, ki mu sledi base64. Narekovaji okoli vrednosti jo ohranijo kot besedilo.

## Povezave

`Shift+F5` naredi povezave do izbora v mapi, ki jo poimenujete.

![Pogovorno okno Ustvari povezavo: kam gre povezava, simbolna ali trda in možnost Relativna povezava](shots/links.svg)

- *Simbolna povezava* naredi majhno datoteko s potjo izvirnika. Lahko kaže na mapo in na drug disk.
- *Trda povezava* da datoteki drugo ime. Deluje samo za datoteke in samo v istem datotečnem sistemu.
- *Relativna povezava* zapiše pot glede na povezavo, tako da je povezavo in izvirnik mogoče premakniti skupaj.
  Velja samo za simbolne povezave.

*Datoteka > Povezave* ima več: urejanje, kam povezava kaže, spreminjanje povezav v relativne ali absolutne, označevanje
prekinjenih povezav in prikaz vseh imen, ki jih ima datoteka s trdimi povezavami.

### Spreminjanje cilja povezav

*Datoteka > Povezave > Uredi cilj povezave* spremeni izbrane simbolne povezave.

- Pri eni izbrani povezavi vrstica vsebuje njen cilj za urejanje. *Relativna povezava* zapiše nov cilj glede na
  povezavo.
- Pri več povezavah *Išči* in *Zamenjaj z* spremenita isti del vsakega cilja, kar potrebuje drevo, ki se je
  premaknilo.

*Naredi relativno* in *Naredi absolutno* prepišeta cilj vsake izbrane povezave na drugi način, tako da doseže isto
datoteko. *Izberi prekinjene povezave* označi vsako povezavo v plošči, ki ne kaže nikamor: tiste, označene z `!` na
seznamu, kadar ta ne prikazuje ikon.

### Vsa imena datoteke

Datoteka s trdimi povezavami ima več imen, morda v različnih mapah. *Datoteka > Povezave > Pokaži trde povezave* najde
vsa imena, ki jih ima datoteka pod kazalcem v svojem datotečnem sistemu, in jih navede v plošči, tako kot
[Iskanje datotek](panels.md#iskanje-datotek) navede, kar je našlo; `Enter` na `..` vrne nazaj. Mape, ki jih ne smete brati,
so preskočene, zato je lahko najdenih manj imen, kot jih datoteka ima. Stolpec *Povezave* podrobnega prikaza pokaže,
koliko imen ima datoteka.

## Razdeli in združi

*Datoteka > Razdeli/združi* deluje na datoteki pod kazalcem, ime datoteke pa določa, katero od obeh stori.

### Razdeljevanje

Vsaka navadna datoteka se razdeli na dele z imeni `IME.001`, `IME.002` in tako naprej, v mapi, ki jo poimenujete.

![Pogovorno okno Razdeli datoteko: kam gredo deli, velikost dela in možnost datoteke z vsoto](shots/split.svg)

- *Vel. dela* je velikost vsakega dela: število bajtov ali število, ki mu sledi `K`, `M` ali `G`, na primer `100M`
  ali `1.44M`.
- *Zapiši datoteko vsote (.crc)* zapiše tudi `IME.crc`, ki vsebuje ime, velikost in kontrolno vsoto datoteke. Z njo je
  mogoče združeno datoteko preveriti.

Datoteka, ki ni večja od enega dela, se ne razdeli. Te dele lahko združijo Total Commander, Double Commander in 7-Zip.

### Združevanje

Na delu (`IME.001`) ali na `IME.crc` nabora ukaz sestavi datoteko nazaj v mapi, ki jo poimenujete. Dele bere po
vrsti, dokler enega ne zmanjka. Z datoteko `.crc` preveri tudi rezultat; če se kontrolna vsota ne ujema, se datoteka
obdrži in o tem ste obveščeni.

## Kodiranje in dekodiranje UU

Kodiranje UU spremeni katero koli datoteko v navadno besedilo, ki ga je mogoče poslati tja, kjer je dovoljeno samo
besedilo.

### Kodiranje

`Ctrl+F7` kodira datoteko pod kazalcem v `IME.uue`. Velika datoteka se zapiše po oddelkih, vsak v svojo datoteko.

![Pogovorno okno Kodiraj UU: datoteka za zapis, predpone, raven kontrolne vsote, vrstic na oddelek in konci vrstic](shots/uu-encode.svg)

- *Predpone* dodajo vrstice pred podatke: datum in čas datoteke, uporabljeno znakovno tabelo in statistiko.
- *Raven kontrole* doda kontrolne vsote, da je ob dekodiranju mogoče najti poškodbe: brez, za celotno datoteko, za
  vsak oddelek, za vsako vrstico ali 64-bitno.
- *Vrstic na oddelek* pove, koliko vrstic podatkov gre v en oddelek.
- *Oblika cilja* izbere, kako se vrstice končajo: kot v DOS ali kot v UNIX.

### Dekodiranje

`Ctrl+F8` dekodira datoteko pod kazalcem v mapo, ki jo poimenujete. Ena datoteka lahko vsebuje več kodiranih datotek
in njihove oddelke v poljubnem vrstnem redu.

- *Preveri obstoječe datoteke* vpraša, preden zamenja datoteko, ki je že tam.
- *Pokaži sporočila o napakah* prikaže vsako napako, najdeno v podatkih.
- *Shrani poškodovane datoteke* zapiše datoteko tudi takrat, ko so bili njeni podatki poškodovani.

## Kontrolne vsote

Seznam kontrolnih vsot vsebuje povzetek vsake datoteke, da je datoteke mogoče pozneje preveriti za poškodbe ali
spremembe.

![Pogovorno okno Izračunaj kontrolne vsote: pet algoritmov, en seznam ali seznam za vsako datoteko in ime seznama](shots/checksums.svg)

*Datoteka > Kodiranje > Kontrolne vsote > Izračunaj* zgosti označene datoteke in vse znotraj označene mape.

- *Algoritem* je *MD5*, *SHA-1*, *SHA-256*, *SHA-512* ali *BLAKE2b*.
- *En seznam za vse datoteke* zapiše en seznam, poimenovan v vrstici *Seznam*. *Vsaka datoteka svoj seznam* zapiše
  seznam ob vsaki datoteki.

*Preveri* prebere označene sezname ali seznam pod kazalcem, znova zgosti datoteke, ki jih navajajo, in sporoči, koliko
se jih je ujemalo. Datoteke, ki se niso ujemale ali manjkajo, so navedene pod *Težave*.

Seznami so tisti, ki jih zapisujeta in preverjata `md5sum`, `sha256sum` in sorodna programa, zato lahko vsaka stran
preveri drugo. Algoritem seznama pove njegovo ime, na primer `.sha256sum`, `.sha256` ali `SHA256SUMS`, sicer pa
dolžina njegovih povzetkov.

## Šifriranje

*Datoteka > Kodiranje > Šifriranje* šifrira in dešifrira datoteke z GnuPG (`gpg`) ali `age`. Program, ki ni nameščen,
je obarvan sivo.

![Pogovorno okno Šifriraj datoteke: program, geslo ali ključi prejemnikov in dve možnosti](shots/encryption.svg)

*Šifriraj* deluje na označenih datotekah in vsem znotraj označene mape. Vsaka datoteka se zapiše ob sebi kot
`IME.gpg` ali `IME.age`.

- *Program* je *GnuPG (gpg)* ali *age*.
- *Šifriraj za* *Geslo*, vpisano dvakrat, ali za *Ključi prejemnikov*. Prejemniki so ločeni s presledki: ID-ji ključev
  ali prstni odtisi za gpg, ključi ali datoteke ključev za age. *Ključi* izbere med ključi programa gpg.
- *ASCII armor* zapiše šifrirane datoteke kot besedilo; gpg jih poimenuje `IME.asc`.
- *Izbriši izvirnike* odstrani vsako datoteko, ko je njena šifrirana kopija zapisana.

*Dešifriraj* deluje na označenih šifriranih datotekah ali tisti pod kazalcem in vsako zapiše nazaj ob sebi pod
imenom brez končnice. Geslo se vpraša samo, kadar ga datoteka potrebuje, in enkrat za vse.

## Pretvori besedilo

*Datoteka > Kodiranje > Pretvori besedilo* prepiše označene besedilne datoteke ali tisto pod kazalcem v drugem
kodiranju ali z drugimi konci vrstic. Vsaka datoteka se spremeni na mestu.

![Pogovorno okno Pretvori besedilne datoteke: kodiranje za zapis, kako brati druge datoteke in konci vrstic](shots/convert-text.svg)

- *Kodiranje* je kodiranje, v katerem se datoteke zapišejo.
- *Beri ne-UTF-8 kot* je kodiranje, ki se predpostavi za datoteko, ki ni UTF-8 in nima oznake vrstnega reda bajtov.
  Če ni izbrano nobeno, se taka datoteka pusti pri miru.
- *Konci vrstic*: *Obdrži od vsake vrstice*, *LF (Unix)*, *CRLF (DOS, Windows)* ali *CR (klasični Mac)*.
- *Obdrži čase datotek* vsaki prepisani datoteki da čas, ki ga je imela.

Datoteka, ki je videti dvojiška, datoteka, katere besedila izbrano kodiranje ne more zapisati, in zelo velika datoteka
se pustijo pri miru, o razlogu pa ste obveščeni. Datoteka, ki bi ostala nespremenjena, se ne zapiše.

## Odpri z

*Datoteka > Odpri z* odpre datoteko pod kazalcem v enem od programov namizja, izbranem s seznama tistih, ki
obravnavajo njeno vrsto, običajni je prvi.

- *Drugi programi* navaja vse druge nameščene programe.
- *Nastavi privzeto* izbere program, v katerem se vrsta odslej odpira, in ne odpre ničesar.
- *Ukaz* vpraša za vaš lastni ukaz. `!.!` v njem pomeni datoteko; brez njega gre ime datoteke na konec. Ukaz se izvede
  v konzoli, vsaka končnica pa hrani zgodovino uporabljenih ukazov.

Potrebuje namizni `gio` ali KDE-jeva orodja; glejte *Integracija z namizjem* na strani
[Komunikacija](settings.md#komunikacija) v nastavitvah. Datoteka na strežniku se najprej prenese. Kar program
spremeni, se ne pošlje nazaj; kar spremeni *Ukaz*, se pošlje, ko se ukaz konča.

`Enter` na datoteki, ki je noben vnos v `extensions.ini` ne prevzame, jo prav tako odpre v namiznem programu, če je
na strani [Plošči datotek](settings.md#plošči-datotek) odkljukano *Ostale datoteke namizju*.

## Tiskanje

`Ctrl+F9` ali *Datoteka > Natisni* natisne izbrane datoteke, potem ko vpraša. Gredo na sistemski tiskalnik prek `lp`
ali `lpr`, kjer ni `lp`, ki tiskata na `$PRINTER` ali privzeti tiskalnik. Mape so preskočene, vsaka datoteka pa
izgubi oznako, ko je šla na tiskalnik. Urejevalnik natisne svoje besedilo s `F8`.
