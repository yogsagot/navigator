# Skráaaðgerðir

Afritun, flutningur, tenglagerð, skipting og kóðun verka á valið: merktar skrár virka spjaldsins, eða skrána undir
bendlinum þegar ekkert er merkt. Flestar aðgerðirnar opnast með möppu hins spjaldsins sem stað fyrir útkomuna.

## Afrita og færa

`F5` afritar valið og `F6` endurnefnir það eða flytur. Báðar opna sama gluggann: línu sem segir hvert á að fara,
afritunarhami og fjóra valkosti.

![Afrita-glugginn: hvert á að afrita, hvað á að gera við skrár sem eru þegar til staðar og fjórir valkostir](shots/copy.svg)

### Hvert

Það sem þú skrifar á línuna ræður því hvað gerist:

| Þú skrifar | Hvað það þýðir |
|---|---|
| Möppu sem er til, eða nafn sem endar á `/` | Skrárnar fara í þá möppu |
| Nafn með `*` eða `?` | Hver skrá er endurnefnd eftir mynstrinu þar sem hún fer |
| Annað nafn, þegar ein skrá er valin | Nýtt nafn skrárinnar |
| Annað nafn, þegar margar skrár eru valdar | Mappa sem er búin til og afritað í |

Mynstur er notað á nafnið og endinguna hvort í sínu lagi: `*.bak` gefur hverri skrá endinguna `bak`. Mynstur án
punkts nær yfir allt nafnið, svo `*` heldur hverju nafni eins og það er.

`F10`, eða hnappurinn *Tré*, velur möppuna úr tré. `Down` á línunni opnar feril þeirra staða sem þú afritaðir á
áður.

### Hvað á að gera við skrár sem eru þegar til staðar

| Hamur | Hvað hann gerir |
|---|---|
| *Yfirskrifa allar til staðar* | Skiptir þeim út án þess að spyrja |
| *Bæta við allar til staðar* | Bætir hverri skrá aftan við þá sem er þegar til |
| *Spyrja fyrir yfirskrift* | Spyr um hverja og eina. Svarið má láta gilda um allar hinar |
| *Sleppa öllum til staðar* | Lætur þær í friði og afritar hinar |
| *Uppfæra gamlar* | Skiptir skrá út aðeins þegar sú sem afrituð er er nýrri |

Þegar spurt er gerir *Endurnefna* þér kleift að gefa afritinu annað nafn í staðinn.

### Valkostir

- *Athuga laust pláss* stöðvar áður en afritað er ef of lítið pláss er á áfangastað.
- *Halda eigindum* heldur heimildum, eiganda og tímum á afritunum. Það sem ekki var hægt að halda er tilkynnt;
  afritunin sjálf heppnast samt.
- *Fylgja tengdum* afritar það sem tengill vísar á, ekki tengilinn sjálfan.
- *Eyða upprunaskrám* eyðir upprunalegu skránum þegar búið er að afrita þær, sem gerir afritunina að flutningi.

Hamurinn og valkostirnir eru munaðir þar til þú hættir í Navigator.

### Meðan það keyrir

Framvindugluggi sýnir hraðann og tímann sem eftir er. *Bakgrunnur* sendir afritunina í burtu svo þú getir haldið
áfram að vinna: prósenta birtist á valmyndastikunni og smellur á hana kallar gluggann fram aftur. Ef afritunin
þarf að spyrja meðan hún er í burtu sýnir prósentan `?` og bíður eftir þér. *Stöðva* spyr áður en afritun er
yfirgefin.

Skrár sem voru afritaðar missa merkingar sínar; skrár sem var sleppt halda þeim.

`Ctrl+Z` tekur afritunina til baka; sjá [Afturkalla](#afturkalla).

## Búa til möppu

`F7` býr til möppu í virka spjaldinu. Skrifaðu slóð eins og `a/b/c` til að búa til allar möppurnar á leiðinni,
eða nokkur nöfn aðskilin með `;` til að búa til margar.

![Gluggi til að búa til möppu, með línu fyrir nafnið](shots/make-directory.svg)

## Hröð endurnefning

`Shift+F6`, eða *Skrá > Endurnefningartól > Hröð endurnefning*, spyr um nýtt nafn skrárinnar undir bendlinum í
litlum glugga. Hún endurnefnir eina skrá þar sem hún er; til að flytja skrá, eða endurnefna margar eftir mynstri,
notaðu `F6`.

## Fjöl-endurnefning

`Alt+A`, eða *Skrá > Endurnefningartól > Fjöl-endurnefna*, endurnefnir merktu skrárnar eftir einu sniði. Listinn í
neðri helmingnum sýnir hvert nýtt nafn áður en nokkuð er gert, og línan undir honum segir hvað er að þegar nafn
er ónothæft: tómt nafn, nafn með `/` í, tvær skrár með sama nafn, eða nafn sem er þegar frátekið.

![Fjöl-endurnefna-glugginn: mynstrin, leita og skipta út, valkostir, teljarinn og listi gamalla og nýrra nafna](shots/multi-rename.svg)

Nýtt nafn verður til í þremur skrefum.

**Mynstrin.** *Nafnamynstur* býr til nafnið og *Endingamynstur* endinguna. Texti er tekinn eins og hann er, og
staðgengill í hornklofum er leystur af hólmi:

| Staðgengill | Stendur fyrir |
|---|---|
| `[N]` | Gamla nafnið án endingar |
| `[N3]` | Þriðja stafinn í því |
| `[N2-5]` | Annan til fimmta staf þess |
| `[N2-]` | Frá öðrum staf og út |
| `[N2,4]` | Fjóra stafi frá öðrum staf |
| `[N-3-]` | Síðustu þrjá stafina |
| `[E]` | Gömlu endinguna, klippta á sama hátt |
| `[P]` | Nafn möppunnar sem skráin er í, klippt á sama hátt |
| `[C]` | Teljari, úr *Teljari*, *Skref* og *Tölustafir* |
| `[C10+5:3]` | Teljari sem byrjar á 10, hækkar um 5 og hefur þrjá tölustafi: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Breytingardagsetning og -tími skrárinnar |
| `[[]` `[]]` | `[` og `]` |

Tómt endingamynstur skilur nafnið eftir án punkts.

**Leita og skipta út.** *Leita að* og *Skipta út með* verka á allt nafnið sem mynstrin bjuggu til.

- *Regluleg segð* tekur leitina sem reglulega segð; í staðgengli má þá nota `\1` fyrir hóp.
- *Hástafanæmt* gerir greinarmun á hástöfum og lágstöfum.
- *Aðeins 1. samsvörun* skiptir út einni samsvörun í hverju nafni, ekki öllum.

**Stafastærð.** *Óbreytt*, *lágstafir*, *HÁSTAFIR*, *Hvert Orð* eða *Aðeins fyrsti*.

*Hreinsa nöfn* lagar nöfn áður en skrefin þrjú eru tekin: bæti sem eru ekki UTF-8 eru lesin í þeirri *Kóðasíða*
sem þú velur, stýristafir verða `_` og nöfn í sömu möppu sem eru aðeins ólík að hástöfum fá númer.

Skrá þar sem nafnið kemur eins út er látin í friði. Nöfn sem skiptast á milli skránna, `a` í `b` og `b` í `a`,
eru endurnefnd rétt.

### Nöfn sem þarf að hreinsa

*Skrá > Endurnefningartól > Velja gölluð nöfn* merkir hverja skrá í spjaldinu sem *Hreinsa nöfn* myndi breyta:
nafn sem er ekki gilt UTF-8, nafn skrifað í sundurliðuðu Unicode-formi, nafn með stýristaf í og nöfn sem eru
aðeins ólík öðru að hástöfum. `Alt+A` með *Hreinsa nöfn* hakað endurnefnir þær síðan.

## Eyða

`F8`, eða `Del` þegar skipanalínan er tóm, eyðir valinu eftir að hafa spurt. `Shift+F8`, `Shift+Del` eða *Skrá >
Eyða einni skrá* eyðir skránni undir bendlinum hvað sem er merkt.

![Eyða-glugginn spyr hvort eyða eigi skrá, með valkostinum Eyða endurkvæmt](shots/erase.svg)

- *Eyða endurkvæmt* eyðir möppum með öllu sem í þeim er án þess að spyrja um hverja og eina.
- *Í ruslið* birtist þegar [Ruslafatan](drives.md#ruslafatan) er í notkun. Sé það ekki hakað er skránum eytt
  fyrir fullt og allt.

Án *Eyða endurkvæmt* er spurt um möppu sem er ekki tóm, og um skrár sem þú hefur ekki skrifheimild á; hverri
spurningu má svara fyrir allar þær sem eftir eru. Hvaða spurningar eru yfirleitt spurðar er stillt á síðunni
[Staðfestingar](settings.md#staðfestingar) í stillingunum.

Löng eyðing má fara í bakgrunn, eins og afritun.

## Afturkalla

`Ctrl+Z`, eða *Skrá > Afturkalla skráaaðgerð*, tekur síðustu skráaaðgerð til baka, og sé ýtt aftur á hana þá
næstu á undan, allt að fimmtíu. Hún segir hvað hún ætlar að gera og spyr fyrst.

| Aðgerð | Hvað Afturkalla gerir |
|---|---|
| Afritun, `F5` eða líming | Fjarlægir það sem afritunin bjó til, en aðeins skrár sem ekkert hefur breytt síðan: í ruslið á diskinum, fyrir fullt og allt annars staðar |
| Flutningur, `F6` eða klipping og líming | Flytur skrárnar til baka |
| Endurnefning, `F6`, `Alt+F6`, `Shift+F6` eða `Alt+A` | Skilar gömlu nöfnunum |
| Eyðing í [Ruslafötuna](drives.md#ruslafatan) | Endurheimtir skrárnar úr ruslinu |
| Ný mappa úr `F7` | Fjarlægir hana, ef hún er enn tóm |

Skrá sem afritun eða flutningur skipti út er farin fyrir fullt og allt, og spurningin segir hversu margar þær
voru. Eyðingu fyrir fullt og allt, eigindabreytingar og tengla er ekki hægt að taka til baka, né heldur afritun
eða flutning inn í eða út úr safnskrá. Listi aðgerðanna lifir þar til Navigator hættir og er sameiginlegur öllum
gluggum skráastjórans. Meðan texti er á skipanalínunni er `Ctrl+Z` látið eftir skipanalínunni.

## Eigindi skráa

`Alt+E` breytir eigindum valsins. Aðeins það sem þú breytir er notað, svo skrár sem eru ólíkar á annan hátt halda
mismuninum. *Endurkvæmt* notar breytinguna líka á allt innan í möppunum.

![Gluggi skráareigindanna á síðunni Hamur: heimildabitarnir, áttundarhamurinn, notandinn, hópurinn og dagsetningin](shots/file-attributes.svg)

- *Hamur* hefur heimildirnar: rist með lestri, skrifi og keyrslu fyrir eigandann, hópinn og aðra, það sama og
  áttundartala, eigandann og hópinn, og dagsetningu og tíma. Í ristinni merkja `R`, `W` og `X` heila röð.
- *ACL* telur upp aðgangsstýringarfærslur umfram hamnum, og bætir þeim við, breytir þeim og fjarlægir þær.
- *Xattrs* telur upp útvíkkuð eigindi.
- *Flögg* hefur flögg skráakerfisins, svo sem óbreytanleg og aðeins-viðbót.

Reitur sem sýnir `?` þýðir að skrárnar eru ólíkar þar; láttu hann í friði til að halda hverri skrá eins og hún er.

### ACL-færslur

*Bæta við* og *Breyta* á síðunni *ACL* opna eina færslu. *Gerð* segir hvort hún nefnir notanda eða hóp, *Nafn*
velur hvern, og *Heimildir* eru *Lesa*, *Skrifa* og *Keyra*. *Sjálfgefin, nýjar skrár erfa* gerir hana að
sjálfgefinni færslu möppu: það sem er búið til í möppunni erfir hana.

### Útvíkkuð eigindi

*Bæta við* og *Breyta* á síðunni *Xattrs* opna eitt eigindi, *Nafn* þess og *Gildi*. Gildi er texti, eða `0x`
fylgt af sextándakerfisstöfum, eða `0s` fylgt af base64. Gæsalappir utan um gildi halda því sem texta.

## Tenglar

`Shift+F5` býr til tengla á valið í möppunni sem þú nefnir.

![Gluggi til að búa til tengil: hvert tengillinn fer, táknrænn eða harður, og valkosturinn Afstæður tengill](shots/links.svg)

- *Táknrænn tengill* býr til litla skrá sem geymir slóð upprunalegu skrárinnar. Hann getur vísað á möppu, og á
  annan disk.
- *Harður tengill* gefur skrá annað nafn. Hann virkar aðeins á skrár, og aðeins innan sama skráakerfis.
- *Afstæður tengill* skrifar slóðina afstæða við tengilinn, svo hægt er að flytja tengilinn og upprunann saman.
  Hann gildir aðeins um táknræna tengla.

*Skrá > Tengingar* hefur fleira: að breyta því hvert tengill vísar, að gera tengla afstæða eða algilda, að merkja
brotna tengla og að sýna öll nöfn harðtengdrar skrár.

### Að breyta því hvert tengill vísar

*Skrá > Tengingar > Breyta marki tengils* breytir völdu táknrænu tenglunum.

- Með einn tengil valinn geymir lína markið hans til að breyta. *Afstæður tengill* skrifar nýja markið afstætt við
  tengilinn.
- Með marga breyta *Leita að* og *Skipta út með* sama hluta hvers marks, sem er það sem tré sem var flutt þarfnast.

*Gera afstæðan* og *Gera algildan* endurskrifa mark hvers valins tengils á hinn veginn, svo það nái til sömu
skrár. *Velja brotna tengla* merkir hvern tengil í spjaldinu sem vísar á ekkert: þá sem eru merktir `!` í
listanum þegar hann sýnir engin tákn.

### Öll nöfn skráar

Skrá með hörðum tenglum hefur mörg nöfn, kannski í ólíkum möppum. *Skrá > Tengingar > Sýna harða tengla* finnur
hvert nafn sem skráin undir bendlinum hefur á skráakerfi sínu og telur þau upp í spjaldinu, eins og
[Finna skrá](panels.md#finna-skrá) telur upp það sem hún fann; `Enter` á `..` fer til baka. Möppur sem þú mátt ekki
lesa eru látnar fram hjá fara, svo færri nöfn kunna að finnast en skráin hefur. Dálkurinn *Tenglar* í ítarlegu
sýninni sýnir hversu mörg nöfn skrá hefur.

## Skipta og sameina

*Skrá > Skipta/sameina* verkar á skrána undir bendlinum, og nafn skrárinnar ræður hvort af þessu tvennu það gerir.

### Skipting

Hverri venjulegri skrá er skipt í hluta sem heita `NAME.001`, `NAME.002` og svo framvegis, í möppunni sem þú
nefnir.

![Gluggi til að skipta skrá: hvert hlutarnir fara, stærð hlutar og valkosturinn um gátskrá](shots/split.svg)

- *Stærð hluta* er stærð hvers hluta: fjöldi bæta, eða tala fylgt af `K`, `M` eða `G`, eins og `100M` eða `1.44M`.
- *Skrifa gátskrá (.crc)* skrifar líka `NAME.crc`, sem geymir nafn skrárinnar, stærð og gátsummu. Með henni er
  hægt að sannreyna sameinuðu skrána.

Skrá sem er ekki stærri en einn hluti er ekki skipt. Total Commander, Double Commander og 7-Zip geta sameinað
þessa hluta.

### Sameining

Á hluta (`NAME.001`) eða á `NAME.crc` í safni setur skipunin skrána saman aftur í möppunni sem þú nefnir. Hún
les hlutana í röð þar til einn vantar. Með `.crc`-skrá athugar hún líka útkomuna; ef gátsummunni ber ekki saman
er skráin geymd og þér er sagt frá því.

## UU-kóðun og afkóðun

UU-kóðun breytir hvaða skrá sem er í venjulegan texta sem má senda þangað sem aðeins texti er leyfður.

### Kóðun

`Ctrl+F7` kóðar skrána undir bendlinum í `NAME.uue`. Stór skrá er skrifuð í hlutum, eina skrá hvern.

![UU-kóðunargluggi: skráin sem skrifuð er, forskeytin, gátstigið, línur á hluta og línulokin](shots/uu-encode.svg)

- *Forskeyti* bæta línum fyrir framan gögnin: dagsetningu og tíma skrárinnar, stafatöflunni sem notuð var og
  tölfræði.
- *Gátstig* bætir við gátsummum svo hægt sé að finna skemmdir við afkóðun: engar, á alla skrána, á hvern hluta, á
  hverja línu, eða 64 bita gátsummu.
- *Línur á hluta* er hversu margar gagnalínur fara í einn hluta.
- *Snið skrár* velur hvernig línur enda: eins og á DOS, eða eins og á UNIX.

### Afkóðun

`Ctrl+F8` afkóðar skrána undir bendlinum í möppuna sem þú nefnir. Ein skrá getur geymt margar kóðaðar skrár og
hluta þeirra í hvaða röð sem er.

- *Athuga skrár til staðar* spyr áður en skrá sem er þegar til er skipt út.
- *Sýna villuboð* sýnir hverja villu sem finnst í gögnunum.
- *Geyma gallaðar skrár* skrifar skrá jafnvel þegar gögn hennar voru skemmd.

## Gátsummur

Gátsummulisti geymir kjötkássu hverrar skrár, svo hægt sé að athuga síðar hvort skrárnar hafi skemmst eða breyst.

![Gluggi til að reikna gátsummur: fimm reiniritum, einn listi eða listi á hverja skrá, og heiti listans](shots/checksums.svg)

*Skrá > Kóðun > Gátsummur > Reikna* býr til kjötkássu merktu skránna, og alls sem er innan í merktri möppu.

- *Reiniritið* er *MD5*, *SHA-1*, *SHA-256*, *SHA-512* eða *BLAKE2b*.
- *Einn listi fyrir allar* skrifar einn lista, nefndan á línunni *Listaskrá*. *Hver skrá sinn lista* skrifar lista
  við hlið hverrar skráar.

*Sannreyna* les merktu listana, eða listann undir bendlinum, býr aftur til kjötkássu skránna sem þeir nefna og
tilkynnir hversu margar stóðust. Skrár sem stóðust ekki, eða vantar, eru taldar upp undir *Vandamál*.

Listarnir eru þeir sem `md5sum`, `sha256sum` og skyld forrit skrifa og athuga, svo hvor hlið getur sannreynt
hina. Reiniritið í lista ræðst af nafni hans, svo sem `.sha256sum`, `.sha256` eða `SHA256SUMS`, og annars af
lengd kjötkássanna.

## Dulkóðun

*Skrá > Kóðun > Dulkóðun* dulkóðar og afkóðar skrár með GnuPG (`gpg`) eða `age`. Forrit sem er ekki uppsett er
grátt.

![Gluggi til að dulkóða skrár: forritið, lykilfrasi eða lyklar viðtakenda og tveir valkostir](shots/encryption.svg)

*Dulkóða* verkar á merktu skrárnar, og allt sem er innan í merktri möppu. Hver skrá er skrifuð við hlið sjálfrar
sín sem `NAME.gpg` eða `NAME.age`.

- *Forrit* er *GnuPG (gpg)* eða *age*.
- *Dulkóða fyrir* *Lykilfrasi*, sleginn inn tvisvar, eða *Lyklar viðtakenda*. Viðtakendur eru aðskildir með
  bilum: lykilauðkenni eða fingraför fyrir gpg, lyklar eða skrár með lyklum fyrir age. *Lyklar...* velur úr
  lyklum gpg.
- *ASCII-brynja* skrifar dulkóðuðu skrárnar sem texta; gpg nefnir þær `NAME.asc`.
- *Eyða frumritum* fjarlægir hverja skrá þegar dulkóðaða afritið hennar hefur verið skrifað.

*Afkóða* verkar á merktu dulkóðuðu skrárnar, eða þá sem er undir bendlinum, og skrifar hverja aftur við hlið
sjálfrar sín undir nafni sínu án endingarinnar. Beðið er um lykilfrasa aðeins þegar skrá þarfnast hans, og einu
sinni fyrir þær allar.

## Umbreyta texta

*Skrá > Kóðun > Umbreyta texta* endurskrifar merktu textaskrárnar, eða þá sem er undir bendlinum, í annarri kóðun
eða með öðrum línulokum. Hverri skrá er breytt á staðnum.

![Gluggi til að umbreyta textaskrám: kóðunin sem skrifað er í, hvernig á að lesa aðrar skrár og línuendarnir](shots/convert-text.svg)

- *Kóðun* er kóðunin sem skrárnar eru skrifaðar í.
- *Lesa ekki-UTF-8 sem* er kóðunin sem gert er ráð fyrir í skrá sem er ekki UTF-8 og hefur engin
  bætaröðunarmerki. Sé engin valin er slík skrá látin í friði.
- *Línuendar*: *Halda hverrar línu*, *LF (Unix)*, *CRLF (DOS, Windows)* eða *CR (klassískt Mac)*.
- *Halda tímum* gefur hverri endurskrifaðri skrá þann tíma sem hún hafði.

Skrá sem lítur út fyrir að vera tvíundarskrá, skrá sem valda kóðunin getur ekki skrifað texta hennar í og mjög
stór skrá eru látnar í friði, og þér er sagt hvers vegna. Skrá sem kæmi óbreytt út er ekki skrifuð.

## Opna með

*Skrá > Opna með* opnar skrána undir bendlinum í einu af forritum skjáborðsins, valið úr lista þeirra sem meðhöndla
gerð hennar, það venjulega fyrst.

- *Önnur forrit* telur upp öll önnur uppsett forrit.
- *Gera sjálfgefið* velur forritið sem gerðin opnast í upp frá þessu, og opnar ekkert.
- *Skipun...* biður um skipanalínu að eigin vali. `!.!` í henni stendur fyrir skrána; án þess fer nafn skrárinnar
  aftast. Skipunin keyrir í skipanaglugganum og hver endingin geymir feril þeirra skipana sem notaðar voru.

Þetta krefst `gio` skjáborðsins eða verkfæra KDE; sjá *Samþætting við skjáborð* á síðunni
[Samskipti](settings.md#samskipti) í stillingunum. Skrá á netþjóni er sótt fyrst. Það sem forrit breytir er
ekki sent til baka; það sem *Skipun...* breytir er sent, þegar skipunin lýkur.

`Enter` á skrá sem engin færsla í `extensions.ini` tekur opnar hana líka í forriti skjáborðsins, meðan *Aðrar
skrár á skjáborð* er hakað á síðunni [Skráaspjöld](settings.md#skráaspjöld).

## Prenta

`Ctrl+F9`, eða *Skrá > Prenta*, prentar völdu skrárnar eftir að hafa spurt. Þær fara á prentara kerfisins með
`lp`, eða `lpr` þar sem enginn `lp` er, sem prenta á `$PRINTER` eða sjálfgefinn prentara. Möppur eru látnar fram
hjá fara og hver skrá er afmerkt þegar hún hefur farið á prentarann. Ritillinn prentar texta sinn með `F8`.
