# Mteja wa API

![Ombi katika mteja wa API: mbinu na URL, mazingira, kurasa za ombi, na JSON iliyorudi](shots/api-request.svg)

Mteja wa API hutuma maombi ya HTTP na kuonyesha kinachorudi, kama Postman na Bruno wanavyofanya. Huhifadhi maombi
jinsi Bruno anavyoyahifadhi: **mkusanyiko** ni folda yenye faili ya `bruno.json`, na kila ombi ni faili ya maandishi
ya `.bru` ndani yake, kwa hiyo mkusanyiko unaweza kuvinjariwa kwenye paneli, kuhifadhiwa katika git na kufunguliwa
katika Bruno pia.

`Enter` kwenye faili ya `.bru` hufungua ombi katika dirisha lake. Mengine yako katika *Vifaa > Programu-jalizi > Mteja wa API*:

| Kipengee | Kinachofanya |
|---|---|
| *Ombi jipya...* | Ombi katika folda ya paneli, jina lake likitolewa kwenye kisanduku. Folda isiyo katika mkusanyiko wowote hufanywa kuwa mkusanyiko |
| *Leta cURL...* | Amri ya `curl` iliyobandikwa, ikifunguliwa kama ombi jipya |
| *Leta Postman...* | Mkusanyiko wa Postman (v2.1) hufanywa kuwa mkusanyiko katika folda mpya ndani ya folda ya paneli |
| *Leta OpenAPI...* | Hati ya OpenAPI 3 (JSON au YAML) hufanywa kuwa mkusanyiko: ombi kwa kila operesheni, folda kwa kila lebo, mazingira kwa kila seva |
| *Mazingira...* | Mazingira ya mkusanyiko ambamo paneli iko |
| *Historia...* | Kilichotumwa, kipya kwanza |

## Dirisha la ombi

Mstari wa juu una mbinu, URL na *Tuma*; mstari ulio chini yake una **mazingira** ambayo `{{variables}}` za ombi
hujazwa kutoka kwayo. Chini yake kuna kurasa za ombi:

- *Vigezo vya URL*: hoja (query). Hufuata URL, na URL huifuata.
- *Vichwa*: vichwa vya ombi lenyewe. Vile vya folda zake na vya mkusanyiko (`folder.bru`, `collection.bru`)
  huongezwa linapotumwa, vya ombi lenyewe vikishinda.
- *Mwili*: aina yake -- hakuna, JSON, maandishi, XML, fomu iliyosimbwa kwa URL au fomu ya multipart -- na maandishi
  yake, katika kihariri, au sehemu zake. Sehemu ya multipart ambayo thamani yake ni `@file(path)` hutuma faili hiyo.
- *Uthibitishaji*: hakuna, *inherit* (wa folda au wa mkusanyiko), Basic, Bearer, ufunguo wa API kwenye kichwa au
  kwenye hoja, au OAuth2 client credentials, ambao tokeni yake huletwa mara moja na kuhifadhiwa hadi muda wake uishe.
- *Vigezo*: vigezo vya ombi lenyewe.

Kwenye ukurasa wa mistari, `Ins` huongeza mmoja, `Enter` huuhariri, `Del` huufuta na `Space` huubadilisha kati ya
kutumwa na kuhifadhiwa bila kutumwa, kama vitufe vilivyo kando ya orodha vinavyofanya.

Chini ya kurasa kuna kilichorudi: hali, muda uliochukuliwa na ukubwa, kisha mwili -- JSON ikiwa imepangwa na
kupakwa rangi, Markdown na HTML zikionyeshwa kama `F3` inavyozionyesha -- na vichwa. Kigezo ambacho hakuna kitu
kinachokiweka hutajwa kando ya mazingira, na hutumwa kama kilivyoandikwa.

| Kitufe | Kinachofanya |
|---|---|
| `Ctrl+Enter` | Tuma ombi. *Ombi > Simamisha* hulisimamisha |
| `F2` | Hifadhi ombi kwenye faili yake ya `.bru`. Ombi ambalo halijawahi kuhifadhiwa huuliza jina |
| `F3` | Mwili wa jibu katika dirisha la kitazamaji |
| `Shift+F3` | Mwili wa JSON kama mti wa data wa `F3` |
| `Shift+F2` | Hifadhi mwili wa jibu kwenye faili |

*Ombi > Nakili kama cURL* huweka ombi kwenye ubao wa kunakili kama amri ya `curl`, vigezo vyake vikiwa vimejazwa na
uthibitishaji wake ukiwa umeongezwa. Kuhifadhi huweka pia kile ambacho dirisha halionyeshi: mkusanyiko uliotengenezwa
katika Bruno huhifadhi hati zake na majaribio yake, ambayo mteja wa API haiendeshi.

## Vigezo na mazingira

`{{name}}` katika URL, kichwa, sehemu au mwili hujazwa ombi linapotumwa, kutoka kwa cha kwanza kati ya hivi
kinachokiweka: vigezo vya ombi lenyewe, vya folda zake (iliyo karibu zaidi kwanza), mazingira yaliyochaguliwa, kisha
vya mkusanyiko wenyewe. `{{process.env.NAME}}` husoma faili ya `.env` iliyo kando ya `bruno.json`, kisha mazingira
ya Navigator yenyewe.

*Mazingira...* huorodhesha mazingira ya mkusanyiko (`environments/NAME.bru`) na vigezo vya kila moja. Kigezo
kilichowekwa alama ya *Siri* huhifadhi thamani yake kwenye keyring ya eneo-kazi, kamwe si kwenye faili: faili
hulitaja jina lake tu, kwa hiyo mkusanyiko unaweza kushirikiwa bila nywila na tokeni zake. Bila keyring, weka
thamani ya siri kwenye faili ya `.env` kwa jina lilelile.

## Historia

Kila ombi lililotumwa huhifadhiwa pamoja na kile lilichopata. *Historia...* huyaorodhesha; kichujio huacha tu
mistari yenye kile kilichoandikwa ndani yake. `Enter` hufungua ombi kama lilivyotumwa, bila kuhifadhiwa, jibu lake
likionyeshwa; `F3` huonyesha jibu; `Del` hufuta kipengee. *Futa historia*, kwenye ukurasa wa *Kuanza* wa
*Chaguo > Mipangilio*, huifuta kila mwanzo, kama inavyofanya kwa historia za Navigator yenyewe.

## Kwenye paneli

Safu wima ya *Mbinu*, ikiwekwa alama katika *Usanidi wa safu wima*, huonyesha mbinu ya kila ombi kando ya jina lake.
Kubofya kulia kwenye faili ya `.bru` hutoa *Fungua katika mteja wa API* na *Nakili kama cURL*, ombi kama
lilivyoandikwa.

## Mipangilio

*Chaguo > Mipangilio > Mteja wa API* ina muda wa kusubiri, kama uelekezaji upya hufuatwa na vyeti hukaguliwa, mwili
mkubwa zaidi wa jibu unaosomwa, maombi mangapi historia huhifadhi, na kama `Enter` kwenye faili ya `.bru` huifungua
hapa. Programu-jalizi inahitaji `httpx`; bila hiyo hakuna kinachotumwa, na dirisha la ombi husema kinachopaswa
kusakinishwa.
