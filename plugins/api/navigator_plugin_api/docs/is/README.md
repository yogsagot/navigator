# API-biðlari

![Beiðni í API-biðlaranum: aðferð og URL, umhverfið, síður beiðninnar og JSON-ið sem kom til baka](shots/api-request.svg)

API-biðlarinn sendir HTTP-beiðnir og sýnir hvað kemur til baka, eins og Postman og Bruno gera. Hann geymir beiðnir
á sama hátt og Bruno: **safn** er mappa með skránni `bruno.json`, og hver beiðni í henni er `.bru`-textaskrá, svo
hægt er að skoða safn í spjaldi, geyma það í git og opna það líka í Bruno.

`Enter` á `.bru`-skrá opnar beiðnina í glugga hennar. Annað er í *Tól > Viðbætur > API-biðlari*:

| Færsla | Hvað hún gerir |
|---|---|
| *Ný beiðni...* | Beiðni í möppu spjaldsins, nefnd í glugga. Mappa sem er ekki í neinu safni er gerð að safni |
| *Flytja inn cURL...* | Límd `curl`-skipun, opnuð sem ný beiðni |
| *Flytja inn Postman...* | Postman-safn (v2.1) gert að safni í nýrri möppu í möppu spjaldsins |
| *Flytja inn OpenAPI...* | OpenAPI 3-skjal (JSON eða YAML) gert að safni: beiðni fyrir hverja aðgerð, mappa fyrir hvert merki, umhverfi fyrir hvern þjón |
| *Umhverfi...* | Umhverfi safnsins sem spjaldið er í |
| *Ferill...* | Það sem hefur verið sent, nýjast fyrst |

## Beiðnaglugginn

Efsta línan geymir aðferðina, URL-ið og *Senda*; línan undir henni **umhverfið** sem `{{variables}}` beiðninnar eru
fyllt út frá. Undir þeim eru síður beiðninnar:

- *Færibreytur*: fyrirspurnarstrengurinn. Hann fylgir URL-inu og URL-ið fylgir honum.
- *Hausar*: eigin hausar beiðninnar. Hausum möppna hennar og safnsins (`folder.bru`, `collection.bru`) er bætt við
  þegar hún er send, og hennar eigin ráða.
- *Meginmál*: tegund þess -- ekkert, JSON, texti, XML, URL-kóðað eyðublað eða multipart-eyðublað -- og texti þess í
  ritlinum, eða reitir þess. Multipart-reitur sem hefur gildið `@file(path)` sendir þá skrá.
- *Auðkenning*: engin, *inherit* (möppunnar eða safnsins), Basic, Bearer, API-lykill í haus eða í
  fyrirspurnarstrengnum, eða OAuth2-biðlaraauðkenni, þar sem tókinn er sóttur einu sinni og geymdur þar til hann
  rennur út.
- *Breytur*: eigin breytur beiðninnar.

Á síðu með línum bætir `Ins` einni við, `Enter` breytir henni, `Del` eyðir henni og `Space` skiptir henni á milli
þess að vera send og að vera geymd en ekki send, eins og hnapparnir við hlið listans gera.

Undir síðunum er það sem kom til baka: staðan, hve langan tíma það tók og stærðin, svo meginmálið -- JSON inndregið
og litað, Markdown og HTML sýnt eins og `F3` sýnir það -- og hausarnir. Breyta sem ekkert setur er nefnd við hlið
umhverfisins og send eins og hún er skrifuð.

| Lykill | Hvað hann gerir |
|---|---|
| `Ctrl+Enter` | Sendir beiðnina. *Beiðni > Stöðva* stöðvar hana |
| `F2` | Vistar beiðnina í `.bru`-skrá hennar. Beiðni sem hefur aldrei verið vistuð biður um nafn |
| `F3` | Meginmál svarsins í skoðaraglugga |
| `Shift+F3` | JSON-meginmál sem gagnatré `F3` |
| `Shift+F2` | Vistar meginmál svarsins í skrá |

*Beiðni > Afrita sem cURL* setur beiðnina á klippiborðið sem `curl`-skipun, með breyturnar útfylltar og auðkenninguna
viðbætta. Vistun heldur líka því sem glugginn sýnir ekki: safn sem gert var í Bruno heldur skriftum sínum og prófum,
sem API-biðlarinn keyrir ekki.

## Breytur og umhverfi

`{{name}}` í URL-inu, haus, reit eða meginmálinu er fyllt út þegar beiðnin er send, frá þeirri fyrstu af þessum sem
setur það: eigin breytum beiðninnar, breytum mappna hennar (þeirri næstu fyrst), völdu umhverfi og loks eigin
breytum safnsins. `{{process.env.NAME}}` les `.env`-skrána við hlið `bruno.json`, og svo eigið umhverfi Navigator.

*Umhverfi...* sýnir umhverfi safnsins (`environments/NAME.bru`) og breytur hvers þeirra. Breyta merkt *Leynilegt*
geymir gildi sitt í lyklakippu skjáborðsins, aldrei í skránni: skráin nefnir hana aðeins, svo hægt er að deila safni
án lykilorða þess og tóka. Án lyklakippu skaltu setja gildi leyndarmálsins í `.env`-skrána undir sama nafni.

## Ferill

Hver send beiðni er geymd ásamt því sem hún fékk til baka. *Ferill...* sýnir þær; sían heldur þeim línum sem
innihalda það sem slegið er inn í hana. `Enter` opnar beiðni eins og hún var send, óvistaða, með svarið sýnt; `F3`
sýnir svarið; `Del` eyðir færslunni. *Hreinsa feril*, á síðunni *Ræsing* í *Valkostir > Stillingar*, tæmir hann við
hverja ræsingu, eins og eigin feril Navigator.

## Í spjöldunum

Dálkurinn *Aðferð*, þegar hakað er við hann í *Dálkastillingar*, sýnir aðferð hverrar beiðni við hlið nafns hennar.
Hægrismellur á `.bru`-skrá býður upp á *Opna í API-biðlara* og *Afrita sem cURL*, beiðnina eins og hún er skrifuð.

## Stillingar

*Valkostir > Stillingar > API-biðlari* geymir tímamörkin, hvort framsendingum er fylgt og skilríki athuguð, stærsta
meginmál svars sem er lesið, hve margar beiðnir ferillinn geymir, og hvort `Enter` á `.bru`-skrá opnar hana hér.
Viðbótin þarf `httpx`; án þess er ekkert sent, og beiðnaglugginn segir hvað þarf að setja upp.
