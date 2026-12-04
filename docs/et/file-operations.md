# Failitoimingud

Kopeerimine, teisaldamine, linkimine, tükeldamine ja kodeerimine toimivad valikul: aktiivse paneeli märgitud failidel
või kursori all oleval failil, kui midagi pole märgitud. Enamik neist pakub tulemuse paigutamise kohaks teise paneeli
kataloogi.

## Kopeerimine ja teisaldamine

`F5` kopeerib valiku ja `F6` nimetab selle ümber või teisaldab. Mõlemad avavad sama dialoogiakna: rea, mis ütleb,
kuhu, kopeerimisrežiimid ja neli valikut.

![Kopeerimise aken: kuhu kopeerida, mida teha seal juba olevate failidega ja neli valikut](shots/copy.svg)

### Kuhu

Mida reale kirjutate, see määrab, mis juhtub:

| Kirjutate | Mida see tähendab |
|---|---|
| Olemasolev kataloog või nimi, mis lõpeb märgiga `/` | Failid lähevad sellesse kataloogi |
| Nimi märgiga `*` või `?` | Iga fail nimetatakse sihtkohas selle maski järgi ümber |
| Mis tahes muu nimi, kui valitud on üks fail | Faili uus nimi |
| Mis tahes muu nimi, kui valitud on mitu faili | Kataloog, mis luuakse ja kuhu kopeeritakse |

Maski rakendatakse nimele ja laiendile eraldi: `*.bak` annab igale failile laiendi `bak`. Punktita mask hõlmab kogu
nime, nii et `*` jätab iga nime samaks.

`F10` või nupp *Puu* võimaldab valida kataloogi puust. `Down` real avab varem kopeeritud kohtade ajaloo.

### Mida teha seal juba olevate failidega

| Režiim | Mida see teeb |
|---|---|
| *Kirjuta üle kõik olemasolevad failid* | Asendab need küsimata |
| *Lisa kõigile olemasolevatele failidele* | Lisab iga faili seal juba oleva faili lõppu |
| *Küsi ülekirjutamisel* | Küsib iga faili kohta. Vastuse võib kehtestada kõigile ülejäänutele |
| *Jäta vahele kõik olemasolevad* | Jätab need rahule ja kopeerib ülejäänud |
| *Uuenda vanad failid* | Asendab faili ainult siis, kui kopeeritav on uuem |

Küsimise korral võimaldab *Nimeta ümber* anda koopiale hoopis uue nime.

### Valikud

- *Kontrolli vaba ruumi* peatab enne kopeerimist, kui sihtkohas on liiga vähe ruumi.
- *Säilita atribuudid* säilitab koopiatel õigused, omaniku ja ajad. Mis jäi säilitamata, sellest teatatakse; koopia
  ise õnnestub siiski.
- *Järgi linke* kopeerib selle, millele link osutab, mitte linki ennast.
- *Kustuta allikad* kustutab originaalid pärast kopeerimist, mis teeb kopeerimisest teisaldamise.

Režiim ja valikud jäävad meelde, kuni Navigatorist väljute.

### Töö ajal

Edenemisaken näitab kiirust ja järelejäänud aega. *Taust* saadab kopeerimise taustale, et saaksite edasi töötada:
menüüribale ilmub protsent ja sellel klõpsamine toob akna tagasi. Kui kopeerimisel tekib taustal olles küsimus, näitab
protsent märki `?` ja ootab teid. *Peata* küsib enne kopeerimisest loobumist.

Kopeeritud failid kaotavad märgi; vahele jäetud failid säilitavad selle.

`Ctrl+Z` võtab kopeerimise tagasi; vt [Tagasivõtmine](#tagasivõtmine).

## Kataloogi loomine

`F7` loob aktiivsesse paneeli kataloogi. Kirjutage tee, näiteks `a/b/c`, et luua kõik kataloogid teel, või mitu nime
eraldatuna märgiga `;`, et luua mitu.

![Kataloogi loomise aken nime sisestusreaga](shots/make-directory.svg)

## Kiire ümbernimetamine

`Shift+F6` või *Fail > Ümbernimetamise tööriistad > Kiire ümbernimetamine* küsib väikeses aknas kursori all oleva
faili uue nime. See nimetab ühe faili ümber seal, kus see on; faili teisaldamiseks või mitme ümbernimetamiseks maski
järgi kasutage `F6`.

## Mitme faili ümbernimetamine

`Alt+A` või *Fail > Ümbernimetamise tööriistad > Mitme faili ümbernimetamine* nimetab märgitud failid ümber ühe mustri
järgi. Alumise poole loend näitab kõiki uusi nimesid enne, kui midagi tehakse, ja selle all olev rida ütleb, mis on
valesti, kui nime ei saa kasutada: tühi nimi, nimi märgiga `/`, kahele failile antud sama nimi või nimi, mis on juba
võetud.

![Mitme faili ümbernimetamise aken: maskid, otsing ja asendus, valikud, loendur ning vanade ja uute nimede loend](shots/multi-rename.svg)

Uus nimi tehakse kolmes etapis.

**Maskid.** *Nime mask* ehitab nime ja *Laiendi mask* laiendi. Tekst võetakse nii, nagu see on, ja nurksulgudes
kohatäide asendatakse:

| Kohatäide | Tähendus |
|---|---|
| `[N]` | Vana nimi ilma laiendita |
| `[N3]` | Selle kolmas märk |
| `[N2-5]` | Selle teine kuni viies märk |
| `[N2-]` | Teisest märgist alates |
| `[N2,4]` | Neli märki teisest alates |
| `[N-3-]` | Viimased kolm märki |
| `[E]` | Vana laiend, lõigatuna samamoodi |
| `[P]` | Kataloogi nimi, milles fail on, lõigatuna samamoodi |
| `[C]` | Loendur, mis tuleneb valikutest *Loendur*, *Samm* ja *Numbrid* |
| `[C10+5:3]` | Loendur, mis algab arvust 10, kasvab sammuga 5 ja on kolmekohaline: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Faili muutmise kuupäev ja kellaaeg |
| `[[]` `[]]` | Märgid `[` ja `]` |

Tühi laiendi mask jätab nime ilma punktita.

**Otsing ja asendus.** *Otsi* ja *Asenda* töötavad kogu nimega, mille maskid tegid.

- *Regulaaravaldis* võtab otsitava regulaaravaldisena; asendus võib siis rühma jaoks kasutada `\1`.
- *Tõstutundlik* eristab suuri ja väikseid tähti.
- *Ainult esimene vaste* asendab igas nimes ühe vaste, mitte kõiki.

**Tõst.** *Muutmata*, *väiketähed*, *SUURTÄHED*, *Sõnad Suure tähega* või *Ainult esimene*.

*Puhasta nimed* parandab nimed enne kolme etappi: baidid, mis pole UTF-8, loetakse valitud *Koodilehelt*,
juhtmärgid muutuvad märgiks `_` ja ühe kataloogi nimed, mis erinevad ainult tõstu poolest, nummerdatakse.

Fail, mille nimi tuleb sama, jäetakse rahule. Nimed, mis failide vahel vahetuvad, `a` nimeks `b` ja `b` nimeks `a`,
nimetatakse õigesti ümber.

### Nimed, mis vajavad puhastamist

*Fail > Ümbernimetamise tööriistad > Vali halvad nimed* märgib paneelis iga faili, mille nime *Puhasta nimed* muudaks:
nimi, mis pole kehtiv UTF-8, nimi lahutatud Unicode'i kujul, nimi juhtmärgiga ja nimed, mis erinevad teisest ainult
suurtähtede poolest. `Alt+A` märgitud valikuga *Puhasta nimed* nimetab need siis ümber.

## Kustutamine

`F8` või `Del` tühja käsureaga kustutab valiku pärast küsimist. `Shift+F8`, `Shift+Del` või *Fail > Kustuta üks fail*
kustutab kursori all oleva faili, olenemata sellest, mis on märgitud.

![Kustutamise aken, mis küsib, kas fail kustutada, valikuga Rekursiivselt](shots/erase.svg)

- *Rekursiivselt* kustutab kataloogid koos kogu nende sisuga, iga kohta eraldi küsimata.
- *Teisalda prügikasti* on näha, kui [Prügikasti](drives.md#prügikast) kasutatakse. Märkimata korral kustutatakse
  failid jäädavalt.

Ilma valikuta *Rekursiivselt* küsitakse mittetühja kataloogi kohta ja failide kohta, millele te kirjutada ei saa;
igale küsimusele võib vastata kõigi ülejäänute eest. Millised küsimused üldse esitatakse, seatakse seadete lehel
[Kinnitused](settings.md#kinnitused).

Pikka kustutamist võib taustale saata, nagu kopeerimistki.

## Tagasivõtmine

`Ctrl+Z` või *Fail > Võta failitoiming tagasi* võtab tagasi viimase failitoimingu ja uuesti vajutamine sellele
eelnenu, kuni viiskümmend korda. See ütleb, mida ta teeb, ja küsib enne.

| Toiming | Mida tagasivõtmine teeb |
|---|---|
| Kopeerimine, `F5` või kleepimine | Eemaldab kopeerimise tehtu, aga ainult failid, mida pole vahepeal muudetud: kettal prügikasti, mujal jäädavalt |
| Teisaldamine, `F6` või lõikamine ja kleepimine | Teisaldab failid tagasi |
| Ümbernimetamine, `F6`, `Alt+F6`, `Shift+F6` või `Alt+A` | Annab vanad nimed tagasi |
| Kustutamine [Prügikasti](drives.md#prügikast) | Taastab failid prügikastist |
| `F7` uus kataloog | Eemaldab selle, kui see on veel tühi |

Fail, mille kopeerimine või teisaldamine asendas, on jäädavalt kadunud ja küsimus ütleb, mitu neid oli. Jäädavat
kustutamist, atribuute ja linke ei saa tagasi võtta, samuti mitte kopeerimist ega teisaldamist arhiivi või arhiivist.
Toimingute loend kestab, kuni Navigator suletakse, ja on ühine kõigile failihalduri akendele. Kui käsureal on tekst,
jääb `Ctrl+Z` käsurea ülesandeks.

## Faili atribuudid

`Alt+E` muudab valiku atribuute. Rakendatakse ainult see, mida muutsite, nii et muus osas erinevad failid säilitavad
oma erinevused. *Rekurs* rakendab muudatuse ka kataloogide kogu sisule.

![Faili atribuutide aken lehel Režiim: õiguste bitid, kaheksandrežiim, kasutaja, rühm ja kuupäev](shots/file-attributes.svg)

- *Režiim* sisaldab õigusi: lugemise, kirjutamise ja käivitamise ruudustik omaniku, rühma ja teiste jaoks, sama mis
  kaheksandarv, omanik ja rühm ning kuupäev ja kellaaeg. Ruudustikus märgivad `R`, `W` ja `X` terve rea.
- *ACL* loetleb pääsuõiguste kirjed režiimi kõrval ning lisab, muudab ja eemaldab neid.
- *Xattrs* loetleb laiendatud atribuudid.
- *Lipud* sisaldab failisüsteemi lippe, näiteks muutumatu ja ainult lisamine.

Kast, mis näitab `?`, tähendab, et failid erinevad selles osas; jätke see puutumata, et iga fail jääks selliseks, nagu
ta on.

### ACL-kirjed

*Lisa* ja *Muuda* lehel *ACL* avavad ühe kirje. *Tüüp* ütleb, kas see nimetab kasutaja või rühma, *Nimi* valib, kumba,
ja *Õigused* on *Loe*, *Kirjuta* ja *Käivita*. *Vaikimisi, uute failide jaoks* teeb sellest kataloogi vaikekirje:
kõik, mis kataloogi sees tehakse, pärib selle.

### Laiendatud atribuudid

*Lisa* ja *Muuda* lehel *Xattrs* avavad ühe atribuudi, selle *Nime* ja *Väärtuse*. Väärtus on tekst või `0x`, millele
järgnevad kuueteistkümnendnumbrid, või `0s`, millele järgneb base64. Väärtuse ümber olevad jutumärgid hoiavad selle
tekstina.

## Lingid

`Shift+F5` teeb valiku jaoks linke teie nimetatud kataloogi.

![Lingi loomise aken: kuhu link läheb, sümbollink või kõva link ning valik Suhteline link](shots/links.svg)

- *Sümbolink* teeb väikese faili, mis sisaldab originaali teed. See võib osutada kataloogile ja teisele kettale.
- *Kõva link* annab failile teise nime. See toimib ainult failide puhul ja ainult samas failisüsteemis.
- *Suhteline link* kirjutab tee lingi suhtes, nii et linki ja originaali saab koos teisaldada. See kehtib ainult
  sümbollinkide kohta.

*Fail > Lingid* pakub rohkem: lingi sihtkoha muutmine, linkide suhtelisteks või absoluutseteks tegemine, katkiste
linkide märkimine ja kõigi nimede näitamine, mis kõva lingiga failil on.

### Linkide sihtkoha muutmine

*Fail > Lingid > Lingi sihtkoha muutmine* muudab valitud sümbollinke.

- Ühe lingi valimisel hoiab rida selle sihtkohta, mida saate muuta. *Suhteline link* kirjutab uue sihtkoha lingi
  suhtes.
- Mitme valimisel muudavad *Otsi* ja *Asenda* iga sihtkoha sama osa, mida teisaldatud puu vajab.

*Tee suhteliseks* ja *Tee absoluutseks* kirjutavad iga valitud lingi sihtkoha ümber vastupidisel viisil, jõudes samasse
faili. *Vali katkised lingid* märgib paneelis iga lingi, mis ei osuta kuhugi: need, mis on loendis märgitud `!`, kui
see ikoone ei näita.

### Faili kõik nimed

Kõva lingiga failil on mitu nime, võib-olla eri kataloogides. *Fail > Lingid > Näita kõvalinke* leiab kõik nimed, mis
kursori all olevale failile selle failisüsteemis kuuluvad, ja loetleb need paneelis, nagu [Faili otsing](panels.md#faili-otsing)
loetleb leitu; `Enter` märgil `..` läheb tagasi. Kataloogid, mida te lugeda ei tohi, jäetakse vahele, seega võib nimesid
leiduda vähem, kui failil on. Detailvaate veerg *Lingid* näitab, mitu nime failil on.

## Tükeldamine ja ühendamine

*Fail > Tükelda/ühenda* töötab kursori all oleva failiga ja faili nimi otsustab, kumba neist ta teeb.

### Tükeldamine

Iga tavaline fail tükeldatakse osadeks nimedega `NAME.001`, `NAME.002` jne teie nimetatud kataloogis.

![Faili tükeldamise aken: kuhu osad lähevad, osa suurus ja valik kontrollsumma faili kohta](shots/split.svg)

- *Osa suurus* on iga osa suurus: baitide arv või arv, millele järgneb `K`, `M` või `G`, näiteks `100M` või `1.44M`.
- *Kirjuta kontrollsumma fail (.crc)* kirjutab lisaks faili `NAME.crc`, mis sisaldab faili nime, suurust ja
  kontrollsummat. Sellega saab ühendatud faili kontrollida.

Faili, mis pole suurem kui üks osa, ei tükeldata. Total Commander, Double Commander ja 7-Zip oskavad neid osi ühendada.

### Ühendamine

Osal (`NAME.001`) või komplekti failil `NAME.crc` paneb käsk faili teie nimetatud kataloogis uuesti kokku. See loeb
osi järjest, kuni üks puudub. `.crc` failiga kontrollib see ka tulemust; kui kontrollsumma ei klapi, fail säilitatakse
ja teile teatatakse.

## UU kodeerimine ja dekodeerimine

UU kodeering muudab mis tahes faili lihttekstiks, mida saab saata sinna, kus on lubatud ainult tekst.

### Kodeerimine

`Ctrl+F7` kodeerib kursori all oleva faili failiks `NAME.uue`. Suur fail kirjutatakse jaotistena, igaüks eraldi
failina.

![UU kodeerimise aken: kirjutatav fail, eesliited, kontrollsumma tase, ridu jaotises ja reavahetused](shots/uu-encode.svg)

- *Eesliited* lisavad enne andmeid ridu: faili kuupäev ja kellaaeg, kasutatud märgitabel ja statistika.
- *Kontrolli tase* lisab kontrollsummad, et kahjustusi saaks dekodeerimisel leida: puudub, kogu faili, iga jaotise,
  iga rea või 64-bitine.
- *Ridu jaotises* on see, mitu andmerida läheb ühte jaotisse.
- *Sihtvorming* valib, kuidas read lõpevad: nagu DOS-is või nagu UNIX-is.

### Dekodeerimine

`Ctrl+F8` dekodeerib kursori all oleva faili teie nimetatud kataloogi. Üks fail võib sisaldada mitut kodeeritud faili
ja nende jaotisi mis tahes järjekorras.

- *Kontrolli olemasolevaid faile* küsib enne seal juba oleva faili asendamist.
- *Näita vigu* näitab iga andmetes leitud viga.
- *Hoia vigased failid alles* kirjutab faili ka siis, kui selle andmed olid kahjustatud.

## Kontrollsummad

Kontrollsummade loend sisaldab iga faili räsi, et faile saaks hiljem kahjustuste või muutuste suhtes kontrollida.

![Kontrollsummade arvutamise aken: viis algoritmi, üks loend või loend iga faili kohta ning loendi nimi](shots/checksums.svg)

*Fail > Kodeering > Kontrollsummad > Arvuta* arvutab märgitud failide ja märgitud kataloogi kogu sisu räsid.

- *Algoritm* on *MD5*, *SHA-1*, *SHA-256*, *SHA-512* või *BLAKE2b*.
- *Üks loend kõigile failidele* kirjutab ühe loendi, mille nimi on real *Loend*. *Igale failile oma loend* kirjutab
  loendi iga faili kõrvale.

*Kontrolli* loeb märgitud loendid või kursori all oleva loendi, arvutab neis nimetatud failide räsid uuesti ja teatab,
mitu klappis. Failid, mis ei klappinud või puuduvad, on loetletud jaotises *Probleemid*.

Loendid on need, mida `md5sum`, `sha256sum` ja nende sugulased kirjutavad ja kontrollivad, nii et kumbki pool saab
teise loendeid kontrollida. Loendi algoritm selgub selle nimest, näiteks `.sha256sum`, `.sha256` või `SHA256SUMS`, ja
muidu selle räsude pikkusest.

## Krüpteerimine

*Fail > Kodeering > Krüpteerimine* krüpteerib ja dekrüpteerib faile GnuPG-ga (`gpg`) või programmiga `age`.
Paigaldamata programm on hallina.

![Failide krüpteerimise aken: programm, parool või saajate võtmed ja kaks valikut](shots/encryption.svg)

*Krüpteeri* töötab märgitud failidega ja märgitud kataloogi kogu sisuga. Iga fail kirjutatakse selle enda kõrvale
nimega `NAME.gpg` või `NAME.age`.

- *Programm* on *GnuPG (gpg)* või *age*.
- *Meetod* on *Parool*, mis sisestatakse kaks korda, või *Saajate võtmed*. Saajad eraldatakse tühikutega: gpg puhul
  võtme ID-d või sõrmejäljed, age puhul võtmed või võtmefailid. *Võtmed...* valib gpg võtmete hulgast.
- *ASCII armor* kirjutab krüpteeritud failid tekstina; gpg nimetab need `NAME.asc`.
- *Kustuta originaalid* eemaldab iga faili pärast selle krüpteeritud koopia kirjutamist.

*Dekrüpteeri* töötab märgitud krüpteeritud failidega või kursori all oleva failiga ja kirjutab iga tagasi selle enda
kõrvale nimega ilma laiendita. Parooli küsitakse ainult siis, kui fail seda vajab, ja üks kord kõigi jaoks.

## Teksti teisendamine

*Fail > Kodeering > Teisenda tekst* kirjutab märgitud tekstifailid või kursori all oleva faili ümber teises
kodeeringus või muude reavahetustega. Iga fail muudetakse kohapeal.

![Tekstifailide teisendamise aken: kirjutatav kodeering, kuidas lugeda muid faile ja reavahetused](shots/convert-text.svg)

- *Kodeering* on kodeering, milles failid kirjutatakse.
- *Loe mitte-UTF-8 kui* on kodeering, mida eeldatakse failile, mis pole UTF-8 ja millel pole baidijärjekorra märki.
  Kui ühtegi pole valitud, jäetakse selline fail rahule.
- *Reavahetused*: *Säilita iga rea oma*, *LF (Unix)*, *CRLF (DOS, Windows)* või *CR (klassikaline Mac)*.
- *Säilita ajad* annab iga ümber kirjutatud failile selle aja, mis tal oli.

Fail, mis näeb välja binaarne, fail, mille teksti valitud kodeering kirjutada ei oska, ja väga suur fail jäetakse
rahule ning teile öeldakse, miks. Faili, mis tuleks muutumatuna, ei kirjutata.

## Ava programmiga

*Fail > Ava programmiga* avab kursori all oleva faili ühes töölaua rakenduses, mis valitakse nende rakenduste
loendist, mis selle tüüpi käsitlevad, tavaline esimesena.

- *Muud rakendused* loetleb kõik teised paigaldatud rakendused.
- *Määra vaikimisi* valib rakenduse, milles see tüüp edaspidi avatakse, ja ei ava midagi.
- *Käsk...* küsib teie enda käsurida. `!.!` selles tähistab faili; ilma selleta pannakse faili nimi lõppu. Käsk
  töötab konsoolis ja iga laiend peab kasutatud käskude ajalugu.

See vajab töölaua `gio`-d või KDE tööriistu; vt *Töölaua lõimimine* seadete lehel [Side](settings.md#side).
Serveris olev fail tuuakse enne kohale. Mida rakendus muudab, seda tagasi ei saadeta; mida *Käsk...* muudab,
saadetakse, kui käsk lõpeb.

`Enter` failil, mida ükski `extensions.ini` kirje ei võta, avab selle samuti töölaua rakenduses, kui lehel
[Failipaneelid](settings.md#failipaneelid) on märgitud *Muud failid töölauale*.

## Printimine

`Ctrl+F9` või *Fail > Prindi* prindib valitud failid pärast küsimist. Need lähevad süsteemi printerisse käsuga `lp`
või `lpr`, kui `lp`-d pole, mis prindivad printeris `$PRINTER` või vaikeprinteris. Kataloogid jäetakse vahele ja iga
fail eemaldatakse märgitute hulgast, kui see on printerisse läinud. Redaktor prindib oma teksti klahviga `F8`.
