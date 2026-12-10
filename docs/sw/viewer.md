# Kitazamaji

`F3` huonyesha faili iliyo chini ya kielekezi bila kuibadilisha. Hufunguka mara moja bila kujali ukubwa wa faili.

![Kitazamaji kwenye faili ya Python, maandishi yake yakiwa na rangi, na mahali ndani ya faili kwenye fremu ya chini](shots/viewer.svg)

## Vitufe

| Kitufe | Kinachofanya |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Sogeza |
| `F2` | Kunja mistari mirefu, au acha kuikunja |
| `F4` | Badilisha kati ya maandishi, hex na dump |
| `F5` | Nenda kwenye anwani |
| `F6` | Badilisha kichujio cha herufi |
| `F7` | Tafuta; `Shift+F7` hutafuta tena, `Ctrl+F7` kuelekea nyuma |
| `Shift+F3` | Onyesha faili ya Markdown, HTML au kama hiyo ikiwa imeundwa kama ukurasa, au kama chanzo chake |
| `Shift+F4` | Hariri faili |
| `Shift+F5` | Hifadhi faili kwa jina lingine |
| `Shift+F6` | Chagua usimbaji ambao maandishi husomwa kwa kuutumia |
| `Ctrl+T` | Fuatilia mwisho wa faili inayokua |
| `Ctrl+G` | Onyesha mistari tu inayolingana na maandishi |
| `Alt+PgDn` | Orodhesha faili zilizotazamwa awali |
| `Esc`, `F3` | Funga kitazamaji |

![Faili ile ile katika hali ya hex: ofseti, baiti na herufi zinazowakilisha](shots/viewer-hex.svg)

Amri hizo hizo zipo kwenye menyu ya *Tazama*, ambayo huwa kwenye upau wa menyu wakati kitazamaji kimefunguliwa.

Katika hali ya hex unaweza kubadilisha baiti: andika tarakimu za hex juu yake, au bonyeza `Tab` kisha uandike herufi.
`Shift+F2` huandika mabadiliko kwenye faili.

## Kufungua faili

| Kitufe au kipengee | Kinachofanya |
|---|---|
| `F3`, *Faili > Tazama > Kama ilivyo* | Hutazama faili iliyo chini ya kielekezi kwa njia inayoonyesha vizuri zaidi aina yake, kama ilivyo hapa chini |
| `Alt+F3`, *Faili > Tazama > Tazama kwa njia mbadala* | Huitazama katika kitazamaji cha Navigator, kamwe si kama jedwali, jalada au kwa programu ya `viewers.ini` |
| *Faili > Tazama > Kama maandishi*, *Kama heksi* | Hufungua kitazamaji katika hali ya maandishi au hex |
| *Faili > Tazama > Kama hifadhidata* | Hufungua faili ya dBase au SQLite kama [jedwali](#majedwali), vyovyote jina lake lilivyo |
| *Faili > Tazama > Kama lahajedwali* | Hufungua faili ya CSV au TSV kama jedwali |
| *Faili > Tazama > Fungua...* | Hutazama faili unayochagua katika [kisanduku cha faili](dialogs.md#kuchagua-faili), bila kuhitaji kidhibiti cha faili |
| `Alt+PgDn` | Hutazama faili kutoka kwenye orodha ya faili zilizotazamwa awali |

`F3` hufungua faili ya dBase, SQLite au CSV kama jedwali na huingia ndani ya jalada, kama `Enter` ifanyavyo. Vinginevyo,
`viewers.ini` ikitaja programu ya faili hiyo, programu hiyo huionyesha ([uhusishaji wa faili](user-menu.md#uhusishaji-wa-faili));
la sivyo kitazamaji cha Navigator huionyesha. Kisanduku cha *Kitazamaji cha ndani* kikiwa hakijatiwa alama kwenye ukurasa wa
[Mfumo](settings.md#mfumo) wa mipangilio, `F3` huendesha programu ya `viewers.ini`, vinginevyo `$PAGER`.

`F3` kwenye folda hukokotoa ukubwa wa kila kitu kilicho ndani yake.

## Kinachoonyeshwa kwa namna maalum

Faili zingine huonyeshwa kama kitu kingine zaidi ya maandishi yake. `Shift+F3`, au *Tazama > Mwonekano wa markup*,
hubadilisha kati ya hali hiyo na maandishi ya faili yenyewe; alama kwenye fremu ya chini, kama `{Markdown}`, huwa na mstari
juu yake wakati unaona maandishi, na kubofya alama hiyo pia hubadilisha.

![Faili ya Markdown ikionyeshwa kama ukurasa: kichwa chenye mstari chini, aya, orodha yenye vitone na jedwali, na {Markdown} kwenye fremu ya chini](shots/markup-view.svg)

- **Markdown na HTML** huonyeshwa kama ukurasa: vichwa, orodha, majedwali, manukuu na vipande vya msimbo
  vimepangwa, na aya zimepangwa kulingana na upana wa dirisha. Terminal yako inaweza kufungua kiungo kilicho kwenye ukurasa.
  Kutafuta kwa `F7` hutafuta katika maandishi ya faili yenyewe na huonyesha mahali kwenye ukurasa.
- Ukiwa na [programu-jalizi](plugins.md) ya *documents*, **faili za reStructuredText, EPUB, Word na OpenDocument** huonyeshwa kama
  ukurasa pia, na **PDF** kama maandishi yake, ukurasa kwa ukurasa: picha zilizomo huachwa, na `F7` haipati maandishi ya
  PDF, kwa kuwa yamefungashwa ndani ya faili.
- **Sanaa ya ANSI** (`.ans`) huchorwa kwa rangi zake yenyewe, kama skrini ya DOS au BBS ilivyoichora: vitalu na
  mistari yake ya code page 437, rangi zake kumi na sita za VGA, na mienendo yake ya kishale. `Shift+F3` huonyesha
  misimbo yake ya escape badala yake.
- **Picha** huchorwa kama picha kwenye terminal inayoweza kuchora, kupitia itifaki ya picha ya kitty au
  sixel. Aina nyingi za picha zinahitaji kifurushi cha Python Pillow (`pip install navigator-fm[images]`);
  bila hicho ni PNG tu kwenye kitty huchorwa. Mahali pengine baiti za picha huonyeshwa. `--graphics` kwenye
  [mstari wa amri](command-line.md#rangi-na-herufi) husema terminal inaweza kufanya nini pale kuiuliza kunaposhindwa.
- **JSON, YAML, TOML, XML na property list** hufunguka kama maandishi, na `Shift+F3` huzionyesha kama [mti wa
  data](#mti-wa-data).
- **Faili za dBase, SQLite na CSV** hufunguka kama [jedwali](#majedwali) la rekodi katika dirisha lake lenyewe.

Faili kubwa kuliko MB 4, au picha kubwa kuliko MB 64, huonyeshwa kama maandishi yake. Mipangilio ya
[Aina za kitazamaji](settings.md#aina-za-kitazamaji) husema ni aina zipi huonyeshwa kwa namna maalum, na kwa vinyago vipi vya faili.

## Quick view

`Ctrl+Q` huonyesha faili iliyo chini ya kielekezi mahali pa paneli nyingine, na hufuata kielekezi kinaposogea. `Tab`
huhamishia kibodi kwenye mwonekano huo, ambapo vitufe vya kitazamaji hufanya kazi.

![Quick view mahali pa paneli ya kulia: maandishi ya faili ya LICENSE iliyo chini ya kielekezi cha paneli ya kushoto](shots/quick-view.svg)

## Kutafuta

`F7` hutafuta katika faili. `Shift+F7` hutafuta tena na `Ctrl+F7` hutafuta kuelekea nyuma.

![Kisanduku cha kutafuta cha kitazamaji: maandishi, maandishi yale yale kama baiti za hex, chaguo na mwelekeo](shots/viewer-find.svg)

- *Tafuta* ni maandishi ya kutafuta. *Heksi* ni utafutaji ule ule ulioandikwa kama baiti kwa tarakimu za hex; andika
  katika mstari unaofaa zaidi kile unachotafuta.
- *Herufi kubwa/ndogo* hutofautisha herufi kubwa na ndogo.
- *Maneno kamili* huruka maandishi yaliyo sehemu ya neno refu zaidi.
- *Mwelekeo*: *Mbele* kuelekea mwisho wa faili, au *Nyuma* kuelekea mwanzo wake.

Utafutaji wa faili kubwa huonyesha maendeleo yake, na *Simamisha*, `Esc` au `Enter` huukomesha.

## Nenda kwenye anwani

`F5` katika hali ya hex huuliza *Anwani*, nafasi ndani ya faili iliyoandikwa kwa hex, na huonyesha faili kuanzia hapo.

## Chuja mistari

`Ctrl+G`, au *Tazama > Chuja mistari*, huonyesha mistari tu iliyo na maandishi.

![Kisanduku cha Chuja mistari: maandishi error, na chaguo za Usemi wa kawaida, Herufi kubwa/ndogo na Geuza](shots/filter-lines.svg)

- *Usemi wa kawaida (regex)* huchukulia maandishi kama usemi wa kawaida.
- *Herufi kubwa/ndogo* hutofautisha herufi kubwa na ndogo.
- *Geuza (mistari isiyolingana)* huonyesha mistari isiyo na maandishi hayo.

## Mti wa data

`Shift+F3` kwenye faili ya JSON, YAML, TOML, XML au property-list huonyesha data yake kama mti, na `Shift+F3` tena hurudi
kwenye maandishi. Safu ya chini ni njia ya nodi iliyo chini ya kielekezi.

![Mti wa data wa faili ya JSON: funguo na thamani zake, matawi ya panels na servers yakiwa wazi, na .panels, njia ya nodi iliyo chini ya kielekezi, chini kabisa](shots/data-tree.svg)

| Kitufe | Kinachofanya |
|---|---|
| `F7` | Tafuta funguo na thamani; `Shift+F7` hutafuta tena |
| `Ctrl+S` | Tafuta ufunguo unapouandika |
| `Ctrl+Ins` | Nakili njia ya nodi kwenye ubao wa kunakili |
| `Ctrl+Shift+C` | Nakili thamani ya nodi kwenye ubao wa kunakili |
| `Shift+F4` | Hariri faili |
| `Esc` | Funga dirisha |

Menyu ya *Data* ina amri hizo hizo, na *Panua zote*.

## Kutafuta kwenye jedwali

`F7` kwenye jedwali hutafuta maandishi katika rekodi. `Shift+F7` hurudia utafutaji.

- *Tafuta* ni maandishi ya kutafuta.
- *Herufi kubwa/ndogo* hutofautisha herufi kubwa na ndogo.
- *Upeo*: *Sehemu ya kishale* hutafuta tu kwenye safu wima ambayo kielekezi kimo, *Sehemu zote* katika kila safu wima.
- *Mwelekeo*: *Mbele* kutoka kwenye kielekezi kuelekea rekodi ya mwisho, *Nyuma* kuelekea ya kwanza, au *Upeo wote*
  kuanzia rekodi ya kwanza.

## Majedwali

Faili ya dBase, SQLite au CSV hufunguka kama jedwali la rekodi.

![Faili ya CSV kama jedwali: safu ya kichwa yenye safu wima tano na rekodi nane, na 1/8 kwenye fremu ya chini](shots/table-view.svg)

- `F2` huonyesha muundo wa jedwali: sehemu zake na aina zake.
- `F3` kwenye sehemu ya memo huonyesha maandishi ya memo katika kisanduku, ambapo vitufe vya kitazamaji hufanya kazi.
- `F6` kwenye faili ya SQLite huuliza swali (query). Swali la kusoma pekee ndilo huendeshwa; faili haibadilishwi kamwe.
- `Shift+F6` kwenye faili ya CSV au TSV huweka jinsi inavyogawanywa kuwa seli: *Kitenganishi* (*Koma*, *Nukta mkato*,
  *Kichupo*, *Mstari wima*, au *Nyingine* pamoja na herufi iliyoandikwa kando yake), kama *Safu ya kwanza ni kichwa*, na
  *Usimbaji*.
