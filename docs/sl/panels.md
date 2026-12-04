# Plošči

Upravitelj datotek prikazuje dve plošči druga ob drugi, vsaka našteva datoteke ene mape. Ena od njiju je aktivna:
ima vrstico s kazalcem, ukazi delujejo na njenih datotekah in za mesto rezultata običajno ponudijo mapo druge
plošče.

![Plošča: najprej mape, nato datoteke z velikostmi ter tri vrstice o datoteki pod kazalcem](shots/panel.svg)

## Premikanje

| Tipka | Kaj naredi |
|---|---|
| `Tab` | Preklopi na drugo ploščo |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Premikajo kazalec |
| `Enter` | Vstopi v mapo ali arhiv, zažene program ali odpre datoteko |
| `Backspace`, `Ctrl+PgUp` | Gre v nadrejeno mapo |
| `Ctrl+\` | Gre v korenski imenik |
| `Ctrl+R` | Znova prebere mapo |
| `Alt+Backspace` | Našteje mape, v katerih ste bili |
| `Alt+=` | Pokaže isto mapo v drugi plošči |
| `Ctrl+U` | Zamenja plošči |

Črke, ki jih natipkate, se zapišejo v ukazno vrstico pod ploščama; glejte [ukazno vrstico](console.md).

Plošča sama znova prebere mapo, ko se v njej kaj spremeni.

## Pogledi

`Ctrl+Y` preklaplja med tremi pogledi plošče:

![Plošča v podrobnem pogledu: ime, velikost, atributi in datum vsake datoteke v stolpcih](shots/panel-detailed.svg)

- *Preprosto*: imena in velikosti.
- *Podrobno*: imena z velikostjo, atributi, lastnikom in datumom v stolpcih. `Alt+K` izbere stolpce.
- *Seznam*: samo imena, v več stolpcih.

V preprostem in podrobnem pogledu `Left` in `Right` pomikata dolga imena. V podrobnem pogledu klik na naslov
stolpca razvrsti po tem stolpcu, drugi klik obrne vrstni red.

`Ctrl+H` pokaže ali skrije skrite datoteke, `Alt+I` pa pokaže ali skrije vrstice pod seznamom.

## Razvrščanje

`Alt+B` izbere vrstni red plošče: po imenu, končnici, velikosti, času, atributih, lastniku ali vrsti, vsakič v
obeh smereh, ali brez razvrščanja. Mape so naštete pred datotekami.

## Označevanje datotek

Ukazi delujejo na označene datoteke ali, če ni nobena označena, na datoteko pod kazalcem.

| Tipka | Kaj naredi |
|---|---|
| `Ins` ali `Space` pri prazni ukazni vrstici | Označi datoteko ali odstrani oznako in se premakne navzdol |
| `Gray +` | Označi datoteke, ki ustrezajo maski |
| `Gray -` | Odstrani oznako datotekam, ki ustrezajo maski |
| `Gray *` | Obrne oznake |
| `Ctrl+A` | Označi vse |

Z miško srednji gumb označi datoteko, vlečenje z njim pa označi vse datoteke, mimo katerih gre. `Shift` ali `Ctrl`
z levim klikom označi od kazalca do datoteke, na katero ste kliknili.

Vrstice pod seznamom povedo, koliko datotek je označenih in kolikšna je njihova skupna velikost.

## Hitro iskanje

`Ctrl+S` začne iskanje po imenu: vtipkajte prve črke in kazalec skoči na prvo ime, ki se z njimi začne.
Ponovni `Ctrl+S` skoči na naslednje. `Esc` konča iskanje; vsaka druga tipka ga konča in naredi, kar sicer naredi,
zato `Enter` vstopi neposredno v najdeno mapo.

## Kopiranje prek odložišča

`Ctrl+C` kopira izbor, `Ctrl+X` ga izreže; `Ctrl+V` v drugi mapi tja prilepi datoteke in vpraša enako kot
[Kopiranje in premikanje](file-operations.md#kopiranje-in-premikanje). `Esc` pozabi datoteke. Te tipke delujejo na plošči,
dokler je ukazna vrstica prazna.

## Druga stran

Stran, ki ni aktivna, lahko namesto plošče prikaže nekaj drugega:

| Tipka | Kaj prikaže |
|---|---|
| `Ctrl+T` | Drevo map |
| `Ctrl+Q` | Hitri predogled datoteke pod kazalcem |
| `Ctrl+L` | [Podatke](#podatkovna-plošča) o mapi, disku in datoteki pod kazalcem |

Ista tipka ploščo vrne. `Ctrl+F1` in `Ctrl+F2` skrijeta levo in desno stran, `Ctrl+P` skrije stran, ki ni
aktivna, `Alt+Left` in `Alt+Right` pa premikata razdelilnik med stranema.

`Alt+F12` preklopi na stolpce Miller: vrsto ozkih stolpcev, po enega za vsako mapo na poti, s predogledom
tega, kar je pod kazalcem.

![Stolpci Miller: mapa src, v njej mapa navkit z datoteko widget.py pod kazalcem ter začetek besedila datoteke widget.py](shots/miller.svg)

## Podatkovna plošča

`Ctrl+L` postavi podatke o aktivni plošči na mesto druge plošče, ponovni `Ctrl+L` pa ploščo vrne. Sledi aktivni
plošči, ko se premikate:

![Podatkovna plošča: mapa in njene vsote, datoteka pod kazalcem z vrsto, velikostjo, časi, atributi, lastnikom in povezavami, velikost, prosti prostor in oznaka diska ter pomnilnik](shots/info-panel.svg)

- ime mape ter koliko datotek vsebuje in kolikšna je njihova velikost;
- datoteka pod kazalcem: vrsta, velikost, časi, atributi, lastnik, število povezav in inode. Slika, zvok, video,
  PDF in program dobijo več: velikost v slikovnih pikah, trajanje, tokove, strani ali knjižnice, ki jih program
  potrebuje. Za zvok in video je potreben FFmpegov `ffprobe`;
- datotečni sistem, na katerem je mapa: njegova velikost, prosti prostor ter naprava ali oznaka. Pri strežniku
  strežnik in način povezave; v arhivu arhiv;
- pomnilnik računalnika, koliko ga smejo programi še uporabiti in koliko ga zaseda Navigator sam;
- informacijska datoteka mape, `DirInfo` ali `File_ID.DIZ`, če obstaja.

Ko je več, kot gre v okno, `Tab` premakne tipkovnico vanjo, da jo pomikate s puščicami, `PgUp` in `PgDn`;
pomika jo tudi kolesce miške. Stran [Info plošča](settings.md#info-plošča) v nastavitvah izbere, katere vrstice so
prikazane.

## Več kot en upravitelj datotek

`Ctrl+F3` odpre še eno okno upravitelja datotek. Za premikanje med okni glejte [Okna](windows.md).

## Datotečne maske

Več pogovornih oken sprejme datotečno masko. Maska je en vzorec ali več, ločenih s `;`, kjer `*` pomeni
poljubno besedilo in `?` poljuben en znak. Vzorec, ki se začne z `-`, izključi, kar ustreza, o imenu pa odloči
zadnji vzorec, ki mu ustreza: `*;-*.bak` je vsaka datoteka razen varnostnih kopij.

## Možnosti plošče

`Alt+S` ali *Plošča > Nastavitve plošče* določi, kako aktivna plošča našteva datoteke. Enake izbire za vsako novo
ploščo so na strani *Privzeto za plošči* v [nastavitvah](settings.md#privzeto-za-plošči).

- *Vrstni red* izbere razvrščanje: po imenu, končnici, velikosti, času, atributih, lastniku ali vrsti, ali brez
  njega. *Obratni vrstni red* ga obrne.
- *Velikost mape* prešteje velikost vsake mape in jo prikaže.
- *Trenutna datoteka*, *Izbrane datoteke*, *Vsote* in *Prost prostor* izberejo vrstice, prikazane pod seznamom.
- *Barve datotek* pobarva datoteke glede na njihovo vrsto.
- *Izvršljive najprej* in *Arhivi najprej* naštejeta te datoteke pred drugimi.
- *Maska* omeji ploščo na datoteke, ki ustrezajo [maski](#datotečne-maske).

## Filter

`Alt+Del` ali *Plošča > Izbira > Napredni filter* izbere, katere datoteke plošča prikaže glede na končnice.
Okno našteje `*` in po eno masko za vsako končnico, najdeno v mapi.

![Okno Filter: ena maska za vsako končnico v mapi, dve od njiju označeni](shots/filter.svg)

- `Space` ali `Ins` označi masko in se premakne na naslednjo. `+` označi vse, `-` nobene, `*` obrne oznake.
- *Pokaži* naredi, da plošča prikaže označene maske ali masko pod kazalcem, če nobena ni označena.
- *Skrij* naredi, da jih plošča izpusti.
- *Zapri* zapre okno. Po *Pokaži* in *Skrij* ostane odprto, da lahko izbirate naprej.

Z izbiro `*` je spet prikazano vse.

## Iskanje datotek

`Alt+F7` ali *Datoteka > Išči* išče datoteke po imenu in po vsebini.

![Okno Najdi datoteko: datotečna maska, besedilo za iskanje, možnosti in obseg](shots/find-file.svg)

- *Maska* določa, katera imena iskati. Navadna beseda brez `*` in brez pike najde vsako ime, ki se z njo začne.
- *Besedilo* omeji iskanje na datoteke, ki vsebujejo besedilo. Pustite prazno za iskanje samo po imenu.

### Možnosti

- *Napredno iskanje* uporabi tudi omejitve, določene z gumbom *Napredno*.
- *Razlikuj velikost črk* loči velike in male črke v besedilu.
- *Rekurzivno iskanje* išče tudi v podmapah.
- *Cele besede* preskoči besedilo, ki je del daljše besede.
- *Regularni izraz* prebere besedilo kot regularni izraz, ki se ujema prek vrstic.

### Obseg

- *Cel disk* išče po celotnem disku, na katerem je plošča.
- *Trenutna mapa* išče v mapi plošče.
- *Vsi pogoni* išče po vseh diskih.

### Rezultati

Najdene datoteke so naštete v plošči z naslovom *Išči:* in masko. Tam jih lahko pregledujete, urejate,
kopirate in brišete kot vse druge datoteke; vrstica pod ploščo pove, v kateri mapi je katera. `Enter` na `..`
vas vrne v mapo, iz katere ste iskali.

### Napredno iskanje

Gumb *Napredno* določi omejitve, ki veljajo, dokler je *Napredno iskanje* označeno:

- *Datum po* in *Datum pred* omejita datoteke glede na čas spremembe. Datumi so zapisani leto-mesec-dan, na
  primer `2026-01-31`.
- *Velikost večja od* in *Velikost manjša od* ju omejita po velikosti.
- *Vrsta* ju omeji na izvršljive datoteke, simbolne povezave, skrite datoteke, datoteke samo za branje ali
  pokvarjene povezave.

*Počisti vse* odstrani vse omejitve.

### Zamenjava v datotekah

`Alt+Shift+F7` odpre isto okno z eno vrstico več, *Zamenjaj z*. Datoteke najde enako in v vsaki zamenja
besedilo.

## Ustvarjanje datoteke s seznamom

`Alt+L` ali *Plošča > Ustvari datoteko s seznamom* zapiše imena označenih datotek v besedilno datoteko.

![Okno Ustvari datoteko s seznamom: ime seznama, dejanje za vsako datoteko in dve možnosti](shots/make-list.svg)

- *Ime* je datoteka, ki se zapiše. Če že obstaja, vas vpraša, ali jo zamenjati ali dodati na njen konec.
- *Dejanje*, če je izpolnjeno, spremeni seznam v skripto: ena vrstica na datoteko, z imenom datoteke,
  vstavljenim v besedilo, ki ga podate. Več vrstic na datoteko ločite s `;`.
- *Shrani poti v datoteko s seznamom* zapiše celotno pot vsake datoteke, ne samo imena.
- *Samodejno določi potrebo po poteh* zapiše pot samo za datoteko, ki ni v mapi same datoteke s seznamom.

V dejanju te oznake pomenijo dele imena vsake datoteke:

| Napišete | Postane |
|---|---|
| `!` | Ime brez končnice |
| `.!` | Končnica s piko |
| `!\` | Mapa datoteke, zaključena s `/` |
| `!/` | Mapa datoteke, brez končnega `/` |
| `!!` | Znak `!` |

Dejanju brez teh oznak je na konec dodano ime datoteke: `cp` postane `cp ime`.

## Izbor skupine

`Gray +` označi datoteke plošče, ki ustrezajo [datotečni maski](#datotečne-maske), `Gray -` pa jim odstrani oznako.
Sta tudi *Izberi skupino* in *Prekliči izbiro skupine* v meniju *Plošča*.

![Okno Izberi z datotečno masko in možnostjo Razen maske](shots/select-group.svg)

*Razen maske* obrne masko: označene ali odznačene so datoteke, ki ji ne ustrezajo.

## Nastavitev stolpcev

`Alt+K` ali *Plošča > Nastavi stolpce* izbere, kaj podrobni pogled prikaže ob vsakem imenu: *Velikost*,
*Atributi*, *Povezave*, *Lastnik* in *Datum*.

![Okno Nastavitev stolpcev z označenima Velikost in Datum](shots/columns-setup.svg)

- *OK* prikaže stolpce, ki so označeni.
- *Kratko* prikaže samo imena.
- *Polno* prikaže vse stolpce razen *Povezave*.

Stolpci, s katerimi se začne nova plošča, so na strani [Stolpci](settings.md#stolpci) v nastavitvah.

## Iskanje dvojnikov

*Plošča > Najdi dvojnike* v mapi plošče in pod njo poišče datoteke z enako vsebino in jih našteje v plošči, kot
iskanje.

![Okno Najdi dvojnike: datotečna maska za slike, najmanjša velikost in označeno Išči v podmapah](shots/find-duplicates.svg)

- *Maska* izbere, katere datoteke se primerjajo.
- *Najm. velikost* izpusti manjše datoteke.
- *Išči v podmapah* išče tudi v mapah spodaj.

Skupine, ki zapravijo največ prostora, so prve, datoteke ene skupine pa ostanejo skupaj, ne glede na to, kako je
plošča razvrščena. Nič ni označeno: označite kopije, ki jih ne želite, in jih izbrišite z `F8`. Simbolne
povezave so preskočene, dve trdo povezani imeni ene datoteke pa nista dvojnika.

## Ukaz v ploščo

`Alt+Y` ali *Plošča > Ukaz v ploščo* zažene ukaz lupine v mapi plošče in kot seznam plošče izpiše datoteke, ki jih
ukaz izpiše, eno ime datoteke v vrstici. Namenjen je ukazom, ki odgovorijo na vprašanje »katere datoteke?«:

![Okno Ukaz v ploščo z vpisanim git ls-files --modified](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Ukazna vrstica, ki se začne z `|`, naredi isto brez okna.

## Zgodovina map

`Alt+BkSp` ali *Plošča > Zgodovina map* našteje mape, v katerih sta plošči bili, zadnjo prvo. *Pojdi na* v
aktivni plošči odpre tisto pod kazalcem, *Izbriši zapis* pa jo odstrani s seznama.

![Okno Zgodovina map: sedem map, zadnja obiskana prva, ter gumbi Pojdi na, Izbriši zapis in Prekliči](shots/directory-history.svg)

## Pomnjenje mape

*Plošča > Zapomni si za to mapo* shrani vrstni red, pogled in masko, ki jih plošča zdaj prikazuje, ter jih
uporabi, kadar je plošča v tej mapi. *Tudi za njene podmape* vsako mapo spodaj prikaže enako, razen če ima
zapomnjeno svoje.

*Seznam zapomnjenih map* prikaže zapomnjene mape. `Enter` gre v eno od njih, `Del` jo pozabi.
