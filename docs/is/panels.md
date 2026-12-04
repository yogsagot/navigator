# Spjöld

Skráastjórinn sýnir tvö spjöld hlið við hlið og hvort um sig sýnir skrár einnar möppu. Annað þeirra er virkt: það
hefur bendilstikuna, skipanir verka á skrár þess og bjóða yfirleitt möppu hins spjaldsins sem stað fyrir
niðurstöðuna.

![Spjald: möppur fyrst, síðan skrár með stærðum þeirra, og þrjár línur um skrána undir bendlinum](shots/panel.svg)

## Að fara um

| Lykill | Hvað hann gerir |
|---|---|
| `Tab` | Skipta yfir í hitt spjaldið |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Færa bendilinn |
| `Enter` | Fara inn í möppu eða safnskrá, keyra forrit eða opna skrá |
| `Backspace`, `Ctrl+PgUp` | Fara í yfirmöppuna |
| `Ctrl+\` | Fara í rótarmöppuna |
| `Ctrl+R` | Lesa möppuna aftur |
| `Alt+Backspace` | Birta möppurnar sem þú hefur verið í |
| `Alt+=` | Sýna sömu möppu í hinu spjaldinu |
| `Ctrl+U` | Víxla spjöldunum tveimur |

Stafir sem þú skrifar fara á skipanalínuna undir spjöldunum; sjá [skipanalínuna](console.md).

Spjald les möppuna sína aftur af sjálfu sér þegar eitthvað breytist í henni.

## Sýnir

`Ctrl+Y` fer í gegnum þrjár sýnir spjalds:

![Spjald í nákvæmri sýn: nafn, stærð, eigindi og dagsetning hverrar skrár í dálkum](shots/panel-detailed.svg)

- *Einfalt*: nöfn og stærðir.
- *Nákvæmt*: nöfn með stærð, eigindum, eiganda og dagsetningu í dálkum. `Alt+K` velur dálkana.
- *Listi*: eingöngu nöfn, í nokkrum dálkum.

Í einfaldri og nákvæmri sýn fletta `Left` og `Right` löngum nöfnum. Í nákvæmri sýn raðar smellur á fyrirsögn dálks
eftir þeim dálki og annar smellur snýr röðinni við.

`Ctrl+H` sýnir eða felur faldar skrár og `Alt+I` sýnir eða felur línurnar undir listanum.

## Röðun

`Alt+B` velur röð spjalds: eftir nafni, endingu, stærð, tíma, eigindum, eiganda eða tegund, hvort sem er í
hækkandi eða lækkandi röð, eða óraðað. Möppur eru taldar upp á undan skrám.

## Að merkja skrár

Skipanir verka á merktu skrárnar, eða á skrána undir bendlinum þegar engin er merkt.

| Lykill | Hvað hann gerir |
|---|---|
| `Ins`, eða `Space` þegar skipanalínan er tóm | Merkja eða afmerkja skrána og fara niður |
| `Gray +` | Merkja skrár sem passa við mynstur |
| `Gray -` | Afmerkja skrár sem passa við mynstur |
| `Gray *` | Snúa merkingunum við |
| `Ctrl+A` | Merkja allt |

Með músinni merkir miðhnappurinn skrá og dráttur með honum merkir hverja skrá sem farið er yfir. `Shift` eða `Ctrl`
með vinstri smelli merkir frá bendlinum að skránni sem smellt er á.

Línurnar undir listanum segja hversu margar skrár eru merktar og heildarstærð þeirra.

## Hröð leit

`Ctrl+S` hefur leit að nafni: skrifaðu fyrstu stafina og bendillinn fer á fyrsta nafnið sem byrjar á þeim. `Ctrl+S`
aftur fer á það næsta. `Esc` lýkur leitinni; allir aðrir lyklar ljúka henni og gera það sem þeir gera venjulega,
þannig að `Enter` fer beint inn í möppuna sem fannst.

## Afritun í gegnum klippiborðið

`Ctrl+C` afritar valið og `Ctrl+X` klippir það; `Ctrl+V` í annarri möppu límir skrárnar þar og spyr eins og
[Afrita og færa](file-operations.md#afrita-og-færa) gera. `Esc` gleymir skránum. Þessir lyklar verka á spjaldið
meðan skipanalínan er tóm.

## Hin hliðin

Hliðin sem er ekki virk getur sýnt annað í stað spjaldsins:

| Lykill | Hvað hún sýnir |
|---|---|
| `Ctrl+T` | Tré af möppum |
| `Ctrl+Q` | Flýtiskoðun á skránni undir bendlinum |
| `Ctrl+L` | [Upplýsingar](#upplýsingaspjaldið) um möppuna, diskinn og skrána undir bendlinum |

Sami lykill setur spjaldið aftur á sinn stað. `Ctrl+F1` og `Ctrl+F2` fela vinstri og hægri hliðina, `Ctrl+P` felur
hliðina sem er ekki virk, og `Alt+Left` og `Alt+Right` færa skilin milli hliðanna.

`Alt+F12` skiptir yfir í Miller-dálka: röð mjórra dálka, einn fyrir hverja möppu á leiðinni, með forskoðun á því
sem er undir bendlinum.

![Miller-dálkar: möppan src, möppan navkit inni í henni með widget.py undir bendlinum, og upphaf texta widget.py](shots/miller.svg)

## Upplýsingaspjaldið

`Ctrl+L` setur upplýsingar um virka spjaldið í stað hins spjaldsins og `Ctrl+L` aftur setur spjaldið aftur á sinn
stað. Það fylgir virka spjaldinu þegar þú ferð um:

![Upplýsingaspjaldið: mappan og samtölur hennar, skráin undir bendlinum með tegund, stærð, tímum, eigindum, eiganda og tenglum, stærð disksins, laust pláss og merki, og minnið](shots/info-panel.svg)

- nafn möppunnar, og hversu margar skrár hún geymir og stærð þeirra;
- skráin undir bendlinum: tegund hennar, stærð, tímar, eigindi, eigandi, fjöldi tengla og inóða. Mynd, hljóð,
  myndband, PDF og forrit fá meira: stærð í punktum, lengd, strauma, blaðsíður eða bókasöfnin sem forrit þarfnast.
  Það sem hljóð og myndband fá krefst `ffprobe` frá FFmpeg;
- skráakerfið sem mappan er á: stærð þess, laust pláss og tæki þess eða merki. Á netþjóni, netþjónninn og hvernig
  tengingin er gerð; í safnskrá, safnskráin;
- minni tölvunnar, það sem forrit mega enn nota og það sem Navigator sjálfur tekur;
- upplýsingaskrá möppunnar, `DirInfo` eða `File_ID.DIZ`, þegar hún er til.

Þegar meira er til en kemst fyrir færir `Tab` lyklaborðið inn í það til að fletta því með örvunum, `PgUp` og
`PgDn`; músarhjólið flettir því líka. Síðan [Upplýsingaspjald](settings.md#upplýsingaspjald) í stillingunum velur hvaða
línur eru sýndar.

## Fleiri en einn skráastjóri

`Ctrl+F3` opnar annan skráastjóraglugga. Sjá [Glugga](windows.md) um að færa sig milli glugga.

## Skráamynstur

Nokkrir gluggar taka við skráamynstri. Skráamynstur er eitt eða fleiri mynstur aðskilin með `;`, þar sem `*` stendur
fyrir hvaða texta sem er og `?` fyrir einn staf. Mynstur sem byrjar á `-` útilokar það sem það passar við og
síðasta mynstrið sem passar við nafn ræður: `*;-*.bak` er hver skrá nema öryggisafrit.

## Spjaldvalkostir

`Alt+S`, eða *Spjald > Spjaldstillingar*, stillir hvernig virka spjaldið telur upp skrár sínar. Sömu valkostir fyrir
hvert nýtt spjald eru á síðunni *Sjálfgefið spjald* í [stillingunum](settings.md#sjálfgefið-spjald).

- *Raða eftir* velur röðina: eftir nafni, endingu, stærð, tíma, eigindum, eiganda eða tegund, eða óraðað. *Öfug röð*
  snýr henni við.
- *Stærð möppu* reiknar stærð hverrar möppu og sýnir hana.
- *Núverandi skrá*, *Valdar skrár*, *Samtölur* og *Laust pláss* velja línurnar sem sýndar eru undir listanum.
- *Litamerking skráa* litar skrár eftir tegund þeirra.
- *Keyranlegar fyrst* og *Safnskrár fyrst* telja þær skrár upp á undan hinum.
- *Mynstur* takmarkar spjaldið við skrárnar sem passa við [mynstur](#skráamynstur).

## Sía

`Alt+Del`, eða *Spjald > Val > Ítarleg sía*, velur hvaða skrár spjaldið sýnir eftir endingum þeirra. Glugginn
telur upp `*` og eitt mynstur fyrir hverja endingu sem finnst í möppunni.

![Gluggi síunnar: eitt mynstur fyrir hverja endingu í möppunni, tvö þeirra merkt](shots/filter.svg)

- `Space` eða `Ins` merkir mynstur og fer á það næsta. `+` merkir þau öll, `-` ekkert og `*` snýr merkingunum við.
- *Sýna* lætur spjaldið sýna merktu mynstrin, eða það sem er undir bendlinum þegar ekkert er merkt.
- *Fela* lætur spjaldið sleppa þeim.
- *Loka* lokar glugganum. Hann helst opinn eftir *Sýna* og *Fela*, svo þú getir haldið áfram að velja.

Að velja `*` sýnir allt aftur.

## Finna skrá

`Alt+F7`, eða *Skrá > Finna*, leitar að skrám eftir nafni og efni.

![Glugginn Finna skrá: skráamynstur, textinn sem á að finna, valkostir og umfang](shots/find-file.svg)

- *Mynstur* er hvaða nöfn á að leita að. Einfalt orð án `*` og punkts finnur hvert nafn sem byrjar á því.
- *Leitartexti* takmarkar leitina við skrár sem innihalda textann. Hafðu hann tóman til að leita eingöngu að nafni.

### Valkostir

- *Ítarleit* beitir líka takmörkunum sem settar eru með hnappnum *Ítarlegt*.
- *Hástafanæmt* greinir stóra stafi frá litlum í textanum.
- *Endurkvæm leit* leitar líka í undirmöppum.
- *Heil orð* sleppir texta sem er hluti af lengra orði.
- *Regluleg segð* les textann sem reglulega segð, sem er pöruð yfir línur.

### Umfang

- *Allur diskurinn* leitar á öllum disknum sem spjaldið er á.
- *Núverandi mappa* leitar í möppu spjaldsins.
- *Öll drif* leitar á öllum diskum.

### Niðurstöðurnar

Skrárnar sem finnast eru taldar upp í spjaldinu, með titlinum *Finna:* og mynstrinu. Þú getur skoðað þær, breytt
þeim, afritað og eytt þar eins og öðrum skrám; línan undir spjaldinu segir í hvaða möppu hver þeirra er. `Enter` á
`..` fer aftur í möppuna sem þú leitaðir úr.

### Ítarleit

Hnappurinn *Ítarlegt* setur takmarkanir sem gilda meðan *Ítarleit* er hökuð:

- *Dags. eftir* og *Dags. fyrir* takmarka skrárnar eftir því hvenær þeim var breytt. Dagsetningar eru skrifaðar
  ár-mánuður-dagur, til dæmis `2026-01-31`.
- *Stærð meiri en* og *Stærð minni en* takmarka þær eftir stærð.
- *Tegund* takmarkar þær við keyrsluskrár, táknræna tengla, faldar skrár, skrifvarðar skrár eða brotna tengla.

*Hreinsa allt* fjarlægir allar takmarkanir.

### Skipta út í skrám

`Alt+Shift+F7` opnar sama glugga með einni línu í viðbót, *Skipta út með*. Hann finnur skrárnar á sama hátt og
skiptir textanum út í hverri þeirra.

## Búa til listaskrá

`Alt+L`, eða *Spjald > Búa til listaskrá*, skrifar nöfn merktu skránna í textaskrá.

![Glugginn Búa til listaskrá: nafn listans, aðgerð fyrir hverja skrá og tveir valkostir](shots/make-list.svg)

- *Nafn* er skráin sem skrifuð er. Ef hún er þegar til ertu spurð(ur) hvort skipta eigi henni út eða bæta aftan á
  hana.
- *Aðgerð*, þegar hún er fyllt út, breytir listanum í skriftu: ein lína fyrir hverja skrá, með nafni skrárinnar sett
  inn í textann sem þú gefur upp. Nokkrar línur fyrir hverja skrá eru aðskildar með `;`.
- *Geyma slóðir í listaskrá* skrifar alla slóð hverrar skrár, ekki aðeins nafnið.
- *Ákveða slóðir sjálfvirkt* skrifar slóð aðeins fyrir skrá sem er ekki í sömu möppu og listaskráin.

Í aðgerð standa þessi tákn fyrir hluta af nafni hverrar skrár:

| Þú skrifar | Það verður |
|---|---|
| `!` | Nafnið án endingar |
| `.!` | Endingin, með punktinum |
| `!\` | Mappa skrárinnar, með `/` í endann |
| `!/` | Mappa skrárinnar, án síðasta `/` |
| `!!` | Eitt `!` |

Aðgerð án nokkurs þessara fær nafn skrárinnar bætt aftan á: `cp` verður `cp nafn`.

## Velja hóp

`Gray +` merkir skrár spjaldsins sem passa við [skráamynstur](#skráamynstur) og `Gray -` afmerkir þær. Þetta eru
líka *Velja hóp* og *Afvelja hóp* í valmyndinni *Spjald*.

![Glugginn Velja, með skráamynstri og valkostinum Nema mynstur](shots/select-group.svg)

*Nema mynstur* snýr mynstrinu við: skrárnar sem það passar ekki við eru merktar eða afmerktar.

## Dálkastillingar

`Alt+K`, eða *Spjald > Dálkastillingar*, velur hvað nákvæma sýnin sýnir við hlið hvers nafns: *Stærð*, *Eigindi*,
*Tenglar*, *Eigandi* og *Dagsetning*.

![Glugginn Dálkastillingar, með Stærð og Dagsetning hakað](shots/columns-setup.svg)

- *Í lagi* sýnir dálkana sem eru hakaðir.
- *Stutt* sýnir eingöngu nöfn.
- *Fullt* sýnir alla dálka nema *Tenglar*.

Dálkarnir sem nýtt spjald byrjar með eru á síðunni [Dálkar](settings.md#dálkar) í stillingunum.

## Finna tvítök

*Spjald > Finna tvítök* leitar undir möppu spjaldsins að skrám með sama innihaldi og telur þær upp í spjaldinu, eins
og leit gerir.

![Glugginn Finna tvítök: skráamynstur fyrir myndir, lágmarksstærð og Leita í undirmöppum hakað](shots/find-duplicates.svg)

- *Mynstur* velur hvaða skrár eru bornar saman.
- *Lágmarksstærð* sleppir minni skrám.
- *Leita í undirmöppum* leitar líka í möppunum fyrir neðan.

Hóparnir sem sóa mestu plássi koma fyrst og skrár hvers hóps haldast saman hvernig sem spjaldið er raðað. Ekkert er
merkt: merktu afritin sem þú vilt ekki og eyddu þeim með `F8`. Táknrænum tenglum er sleppt og tvö nöfn með hörðum
tengli á sömu skrá teljast ekki tvítök.

## Skipun í spjald

`Alt+Y`, eða *Spjald > Skipun í spjald*, keyrir skeljarskipun í möppu spjaldsins og telur skrárnar sem hún prentar,
eitt skráarnafn í línu, upp sem lista spjaldsins. Hún er fyrir skipanir sem svara „hvaða skrár?“:

![Glugginn Skipun í spjald með git ls-files --modified skrifað](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Skipanalína sem byrjar á `|` gerir það sama án gluggans.

## Möppuferill

`Alt+BkSp`, eða *Spjald > Möppuferill*, telur upp möppurnar sem spjöldin hafa farið í, þá síðustu fyrst. *Fara á*
opnar þá sem er undir bendlinum í virka spjaldinu og *Eyða færslu* fjarlægir hana af listanum.

![Glugginn Möppuferill: sjö möppur, sú síðasta heimsótta fyrst, og hnapparnir Fara á, Eyða færslu og Hætta við](shots/directory-history.svg)

## Að muna möppu

*Spjald > Muna fyrir þessa möppu* geymir röðunina, sýnina og mynstrið sem spjaldið sýnir núna og notar þau hvenær
sem spjald er í þeirri möppu. *Líka undirmöppur* sýnir hverja möppu fyrir neðan á sama hátt, nema ein sé munuð fyrir
sjálfa sig.

*Listi yfir munaðar möppur* sýnir munuðu möppurnar. `Enter` fer í eina og `Del` gleymir henni.
