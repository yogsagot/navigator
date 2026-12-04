# Paneelid

Failihaldur näitab kõrvuti kahte paneeli, millest kumbki loetleb ühe kataloogi faile. Üks neist on aktiivne:
sellel on kursoririba, käsud töötavad selle failidega ja pakuvad tulemuse paigutamiseks tavaliselt teise paneeli
kataloogi.

![Paneel: kõigepealt kataloogid, seejärel failid koos suurustega ja kolm rida kursori all oleva faili kohta](shots/panel.svg)

## Liikumine

| Klahv | Mida ta teeb |
|---|---|
| `Tab` | Lülitub teisele paneelile |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Liigutavad kursorit |
| `Enter` | Siseneb kataloogi või arhiivi, käivitab programmi või avab faili |
| `Backspace`, `Ctrl+PgUp` | Läheb ülemkataloogi |
| `Ctrl+\` | Läheb juurkataloogi |
| `Ctrl+R` | Loeb kataloogi uuesti |
| `Alt+Backspace` | Loetleb kataloogid, kus oled käinud |
| `Alt+=` | Näitab sama kataloogi teises paneelis |
| `Ctrl+U` | Vahetab kaks paneeli omavahel |

Tähtede tippimine kirjutab käsureale paneelide all; vt [käsurida](console.md).

Paneel loeb oma kataloogi ise uuesti, kui selles midagi muutub.

## Vaated

`Ctrl+Y` käib läbi paneeli kolm vaadet:

![Paneel detailses vaates: iga faili nimi, suurus, atribuudid ja kuupäev veergudes](shots/panel-detailed.svg)

- *Lihtne*: nimed ja suurused.
- *Detailne*: nimed koos suuruse, atribuutide, omaniku ja kuupäevaga veergudes. `Alt+K` valib veerud.
- *Loend*: ainult nimed, mitmes veerus.

Lihtsas ja detailses vaates kerivad `Left` ja `Right` pikki nimesid. Detailses vaates sorteerib klõps veeru
pealkirjal selle veeru järgi ja teine klõps pöörab järjekorra ümber.

`Ctrl+H` näitab või peidab peidetud faile ning `Alt+I` näitab või peidab read loendi all.

## Sorteerimine

`Alt+B` valib paneeli järjekorra: nime, laiendi, suuruse, aja, atribuutide, omaniku või tüübi järgi, mõlemas
suunas, või sorteerimata. Kataloogid on loendis enne faile.

## Failide märkimine

Käsud töötavad märgitud failidega või kursori all oleva failiga, kui ühtegi pole märgitud.

| Klahv | Mida ta teeb |
|---|---|
| `Ins` või `Space` tühja käsurea korral | Märgib faili või eemaldab märgi ja liigub allapoole |
| `Gray +` | Märgib failid, mis vastavad maskile |
| `Gray -` | Eemaldab märgi failidelt, mis vastavad maskile |
| `Gray *` | Pöörab märgid ümber |
| `Ctrl+A` | Märgib kõik |

Hiirega märgib faili keskmine nupp ja selle hoidmine all märgib kõik läbitud failid. `Shift` või `Ctrl` koos
vasaku nupu klõpsuga märgib failid kursorist klõpsatud failini.

Read loendi all ütlevad, mitu faili on märgitud ja kui suured need kokku on.

## Kiirotsing

`Ctrl+S` alustab nime järgi otsingut: tippige esimesed tähed ja kursor läheb esimese nime juurde, mis nendega
algab. Uus `Ctrl+S` läheb järgmise juurde. `Esc` lõpetab otsingu; iga muu klahv lõpetab selle ja teeb seda, mida
ta tavaliselt teeb, nii et `Enter` siseneb otse leitud kataloogi.

## Kopeerimine lõikelaua kaudu

`Ctrl+C` kopeerib valiku ja `Ctrl+X` lõikab selle; `Ctrl+V` teises kataloogis kleebib failid sinna ja küsib
samamoodi nagu [Kopeerimine ja teisaldamine](file-operations.md#kopeerimine-ja-teisaldamine). `Esc` unustab failid. Need
klahvid töötavad paneelil, kui käsurida on tühi.

## Teine pool

Pool, mis pole aktiivne, võib paneeli asemel näidata midagi muud:

| Klahv | Mida ta näitab |
|---|---|
| `Ctrl+T` | Kataloogide puud |
| `Ctrl+Q` | Kursori all oleva faili kiirvaadet |
| `Ctrl+L` | [Teavet](#teabepaneel) kataloogi, ketta ja kursori all oleva faili kohta |

Sama klahv toob paneeli tagasi. `Ctrl+F1` ja `Ctrl+F2` peidavad vasaku ja parema poole, `Ctrl+P` peidab poole,
mis pole aktiivne, ning `Alt+Left` ja `Alt+Right` liigutavad poolte vahelist eraldajat.

`Alt+F12` lülitab Milleri veergudele: rida kitsaid veerge, üks iga tee peal oleva kataloogi kohta, ning eelvaade
sellest, mis on kursori all.

![Milleri veerud: kataloog src, selles kataloog navkit, kursor failil widget.py, ja widget.py teksti algus](shots/miller.svg)

## Teabepaneel

`Ctrl+L` paneb teise paneeli asemele teabe aktiivse paneeli kohta ja uus `Ctrl+L` toob paneeli tagasi. See
järgib aktiivset paneeli, kui liigud:

![Teabepaneel: kataloog ja selle kokkuvõtted, kursori all olev fail koos tüübi, suuruse, aegade, atribuutide, omaniku ja linkidega, ketta suurus, vaba ruum ja silt ning mälu](shots/info-panel.svg)

- kataloogi nimi ning mitu faili selles on ja kui suured need on;
- kursori all olev fail: selle tüüp, suurus, ajad, atribuudid, omanik, linkide arv ja i-sõlm. Pilt, heli, video,
  PDF ja programm saavad rohkem: nende suuruse pikslites, pikkuse, vood, leheküljed või raamatukogud, mida
  programm vajab. Heli ja video jaoks on vaja FFmpeg'i `ffprobe`;
- failisüsteem, milles kataloog asub: selle suurus, vaba ruum ning seade või silt. Serveri korral server ja
  ühenduse viis; arhiivi korral arhiiv;
- arvuti mälu, mis on programmidele veel kasutada, ja mida Navigator ise võtab;
- kataloogi teabefail, `DirInfo` või `File_ID.DIZ`, kui see on olemas.

Kui on rohkem, kui mahub, viib `Tab` klaviatuuri sinna, et seda nooltega, `PgUp` ja `PgDn` klahvidega kerida;
ka hiirerull kerib seda. Seadete leht [Teabepaneel](settings.md#teabepaneel) valib, milliseid ridu näidatakse.

## Mitu failihaldurit

`Ctrl+F3` avab uue failihalduri akna. Akende vahel liikumise kohta vt [Aknad](windows.md).

## Failimaskid

Mitu dialoogiakent küsib failimaski. Mask on üks või mitu mustrit, mida eraldab `;`, kus `*` tähistab mis tahes
teksti ja `?` mis tahes ühte märki. Muster, mis algab `-`-ga, jätab välja selle, millele ta vastab, ja nime üle
otsustab viimane muster, mis sellele vastab: `*;-*.bak` on kõik failid peale varukoopiate.

## Paneeli valikud

`Alt+S` või *Paneel > Paneeli seadistus* määrab, kuidas aktiivne paneel oma faile loetleb. Samad valikud kõigi
uute paneelide jaoks on seadete lehel *Paneelide vaikimisi*; vt [seaded](settings.md#paneelide-vaikimisi).

- *Järjestus* valib järjekorra: nime, laiendi, suuruse, aja, atribuutide, omaniku või tüübi järgi või
  sorteerimata. *Vastupidi* pöörab selle ümber.
- *Kataloogi pikkus* arvutab iga kataloogi suuruse ja näitab seda.
- *Praegune fail*, *Valitud failid*, *Kokkuvõtted* ja *Vaba ruum* valivad read, mida loendi all näidatakse.
- *Failide esiletõst* värvib failid tüübi järgi.
- *Käivitatavad ees* ja *Arhiivid ees* loetlevad need failid enne teisi.
- *Mask* piirab paneeli failidega, mis vastavad [maskile](#failimaskid).

## Filter

`Alt+Del` või *Paneel > Valik > Täpsem filter* valib, milliseid faile paneel nende laiendite järgi näitab.
Kastis on `*` ja üks mask iga kataloogist leitud laiendi kohta.

![Filtri kast: üks mask iga kataloogis oleva laiendi kohta, kaks neist märgitud](shots/filter.svg)

- `Space` või `Ins` märgib maski ja liigub järgmise juurde. `+` märgib kõik, `-` mitte ühtki ja `*` pöörab märgid
  ümber.
- *Näita* paneb paneeli näitama märgitud maske või kursori all olevat, kui ühtki pole märgitud.
- *Peida* paneb paneeli need välja jätma.
- *Sulge* sulgeb kasti. See jääb pärast nuppe *Näita* ja *Peida* lahti, nii et saate valimist jätkata.

`*` valimine näitab jälle kõike.

## Faili otsing

`Alt+F7` või *Fail > Otsi* otsib faile nime ja sisu järgi.

![Faili otsingu kast: failimask, otsitav tekst, valikud ja ulatus](shots/find-file.svg)

- *Mask* määrab, milliseid nimesid otsida. Lihtne sõna ilma `*` ja punktita leiab kõik nimed, mis sellega algavad.
- *Tekst* piirab otsingu failidega, mis sisaldavad seda teksti. Jätke tühjaks, et otsida ainult nime järgi.

### Valikud

- *Täpsem otsing* rakendab ka nupuga *Täpsem* seatud piiranguid.
- *Tõstutundlik* eristab tekstis suuri ja väikesi tähti.
- *Rekursiivne otsing* vaatab ka alamkatalooge.
- *Terved sõnad* jätab vahele teksti, mis on pikema sõna osa.
- *Regulaaravaldis* loeb teksti regulaaravaldisena, mida sobitatakse üle ridade.

### Ulatus

- *Kogu ketas* otsib kogu kettalt, millel paneel on.
- *Praegune kataloog* otsib paneeli kataloogist.
- *Kõik kettad* otsib kõigilt ketastelt.

### Tulemused

Leitud failid loetletakse paneelis pealkirjaga *Otsi:* ja mask. Neid saab seal vaadata, redigeerida, kopeerida ja
kustutada nagu mis tahes teisi faile; rida paneeli all ütleb, millises kataloogis iga fail on. `Enter` real `..`
viib tagasi kataloogi, kust otsisite.

### Täpsem otsing

Nupp *Täpsem* seab piirangud, mis kehtivad, kui *Täpsem otsing* on märgitud:

- *Kuupäev pärast* ja *Kuupäev enne* piiravad faile muutmise aja järgi. Kuupäevad kirjutatakse aasta-kuu-päev,
  näiteks `2026-01-31`.
- *Suurus üle* ja *Suurus alla* piiravad neid suuruse järgi.
- *Tüüp* piirab need käivitatavate, sümbollinkide, peidetud failide, kirjutuskaitstud failide või katkiste
  linkidega.

*Tühjenda* eemaldab kõik piirangud.

### Asendamine failides

`Alt+Shift+F7` avab sama kasti ühe lisarealiga, *Asenda*. See leiab failid samal viisil ja asendab teksti igaühes
neist.

## Loendifaili loomine

`Alt+L` või *Paneel > Loo loendifail* kirjutab märgitud failide nimed tekstifaili.

![Loendifaili loomise kast: loendi nimi, tegevus iga faili jaoks ja kaks valikut](shots/make-list.svg)

- *Nimi* on fail, mida kirjutada. Kui see on juba olemas, küsitakse, kas asendada see või lisada selle lõppu.
- *Tegevus*, kui see on täidetud, muudab loendi skriptiks: üks rida iga faili kohta, kusjuures faili nimi pannakse
  teie antud teksti. Mitu rida faili kohta eraldatakse `;`-ga.
- *Kirjuta teed faili* kirjutab iga faili kogu tee, mitte ainult nime.
- *Automaatselt määra teed* kirjutab tee ainult failile, mis pole loendifaili enda kataloogis.

Tegevuses tähistavad need iga faili nime osi:

| Kirjutate | Sellest saab |
|---|---|
| `!` | Nimi ilma laiendita |
| `.!` | Laiend koos punktiga |
| `!\` | Faili kataloog, lõpus `/` |
| `!/` | Faili kataloog ilma lõpu-`/`-ta |
| `!!` | Üks `!` |

Tegevusele, kus ühtki neist pole, lisatakse lõppu faili nimi: `cp` muutub `cp name`.

## Rühma valimine

`Gray +` märgib paneeli failid, mis vastavad [failimaskile](#failimaskid), ja `Gray -` eemaldab nende märgi.
Need on ka *Vali rühm* ja *Tühista rühma valik* menüüs *Paneel*.

![Valimise kast failimaski ja valikuga Välja arvatud mask](shots/select-group.svg)

*Välja arvatud mask* pöörab maski ümber: märgitakse või märk eemaldatakse failidelt, millele see ei vasta.

## Veergude seadistus

`Alt+K` või *Paneel > Veergude seadistus* valib, mida detailne vaade iga nime kõrval näitab: *Suurus*,
*Atribuudid*, *Lingid*, *Omanik* ja *Kuupäev*.

![Veergude seadistuse kast, kus on märgitud Suurus ja Kuupäev](shots/columns-setup.svg)

- *OK* näitab märgitud veerge.
- *Lühike* näitab ainult nimesid.
- *Täielik* näitab kõiki veerge peale veeru *Lingid*.

Veerud, millega uus paneel algab, on seadete lehel [Veerud](settings.md#veerud).

## Duplikaatide otsimine

*Paneel > Leia duplikaadid* otsib paneeli kataloogi alt sama sisuga faile ja loetleb need paneelis, nagu otsing.

![Duplikaatide otsimise kast: piltide failimask, vähim suurus ja märgitud Otsi alamkataloogidest](shots/find-duplicates.svg)

- *Mask* valib, milliseid faile võrreldakse.
- *Vähim suurus* jätab väiksemad failid välja.
- *Otsi alamkataloogidest* vaatab ka allpool olevaid katalooge.

Kõige rohkem ruumi raiskavad rühmad tulevad esimesena ja rühma failid püsivad koos, olenemata sellest, mille järgi
paneel on sorteeritud. Midagi ei märgita: märkige koopiad, mida te ei taha, ja kustutage need klahviga `F8`.
Sümbollingid jäetakse vahele ja ühe faili kaks kõvalingiga nime ei loe duplikaatideks.

## Käsk paneelile

`Alt+Y` või *Paneel > Käsk paneelile* käivitab shelli käsu paneeli kataloogis ja loetleb failid, mida see
väljastab, üks failinimi real, paneeli loendina. See on mõeldud käskudele, mis vastavad küsimusele „millised
failid?“:

![Käsu paneelile kast, kuhu on tipitud git ls-files --modified](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Käsurida, mis algab `|`-ga, teeb sama ilma kastita.

## Kataloogide ajalugu

`Alt+BkSp` või *Paneel > Kataloogide ajalugu* loetleb kataloogid, kus paneelid on käinud, viimane esimesena.
*Mine* avab kursori all oleva aktiivses paneelis ja *Kustuta kirje* eemaldab selle loendist.

![Kataloogide ajaloo kast: seitse kataloogi, viimati külastatud esimesena, ning nupud Mine, Kustuta kirje ja Loobu](shots/directory-history.svg)

## Kataloogi meeldejätmine

*Paneel > Jäta meelde selle kataloogi jaoks* jätab meelde järjestuse, vaate ja maski, mida paneel praegu näitab, ja
kasutab neid alati, kui paneel on selles kataloogis. *Ka selle alamkataloogidele* näitab iga allpool olevat
kataloogi samamoodi, kui just mõni pole eraldi meelde jäetud.

*Meeldejäetud kataloogid* näitab meeldejäetud katalooge. `Enter` läheb ühe juurde ja `Del` unustab selle.
