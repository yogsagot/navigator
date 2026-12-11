# Kihariri

`F4` hufungua faili iliyo chini ya kielekezi kwenye kihariri. Kila amri pia iko kwenye menyu ya *Kihariri*, ambayo
iko kwenye upau wa menyu wakati kihariri kiko wazi.

![Kihariri kwenye faili ya Python: maandishi yamepakwa rangi, na mstari, safu wima, mwisho wa mstari na usimbaji kwenye fremu ya chini](shots/editor.svg)

## Funguo

| Kitufe | Kinachofanya |
|---|---|
| `F2` | Hifadhi |
| `Shift+F2` | Hifadhi kwa jina jingine |
| `Ctrl+F4` | Funga kihariri; huuliza kwanza ikiwa maandishi yalibadilishwa |
| `Alt+Backspace` | Tendua |
| `Alt+Shift+Backspace` | Rudia |
| `Ctrl+Y` | Futa mstari |
| `Ctrl+Backspace` | Futa neno lililo kushoto |
| `Ctrl+N` | Ingiza mstari |
| `F7`, `Ctrl+F7` | [Tafuta na ubadilishe](#kutafuta-na-kubadilisha) |
| `Alt+G` | [Nenda kwenye mstari](#nenda-kwenye-mstari) |
| `Alt+PgUp` | Orodhesha faili zilizohaririwa awali |

## Kufungua faili

| Kitufe au kipengee | Kinachofungua |
|---|---|
| `F4` | Faili iliyo chini ya kielekezi |
| `Alt+F4`, `Ctrl+K`, *Faili > Hariri > Hariri kwa njia mbadala* | Faili iliyo chini ya kielekezi katika kihariri kingine: tazama hapa chini |
| `Shift+F4`, *Faili > Hariri > Hariri faili mpya* | Faili unayoitaja katika [kisanduku cha faili](dialogs.md#kuchagua-faili). Jina ambalo bado halipo litaundwa unapohifadhi |
| *Faili > Hariri > Fungua...* | Faili unayochagua katika kisanduku cha faili, bila kuhitaji kidhibiti cha faili. Jina ambalo bado halipo litaundwa unapohifadhi |
| `Alt+PgUp` | Faili kutoka kwenye orodha ya faili zilizohaririwa awali |

`F4` hutumia kihariri cha Navigator, na *Hariri kwa njia mbadala* programu nyingine: ile ambayo `editors.ini`
inaitaja kwa faili hiyo ([uhusiano wa faili](user-menu.md#uhusishaji-wa-faili)), au vinginevyo orodha ya vihariri
vilivyosakinishwa kwenye terminal, kama `vim` au `nano`, na kile unachochagua huendeshwa katika dirisha lake lenyewe.
Wakati *Kihariri cha ndani* hakijateuliwa kwenye ukurasa wa [Mfumo](settings.md#mfumo) wa mipangilio, funguo hizo
mbili hubadilishana nafasi: `F4` huendesha programu ya `editors.ini`, au vinginevyo `$EDITOR`, na *Hariri kwa njia
mbadala* hutumia kihariri cha Navigator. `Ctrl+K` ipo kwa sababu wasimamizi wengi wa madirisha hufunga terminal kwa
`Alt+F4`.

`F4` kwenye folda hufungua [sifa za faili](file-operations.md#sifa-za-faili) zake.

Faili iliyohaririwa awali hufunguka mahali ulipoiachia.

## Vipande na ubao wa kunakili

Shikilia `Shift` ukihamisha kielekezi, au buruta kwa kipanya, ili kuweka alama kwenye kipande.

| Kitufe | Kinachofanya |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Nakili kipande |
| `Shift+Del`, `Ctrl+X` | Kata kipande |
| `Shift+Ins`, `Ctrl+V` | Bandika |
| `Ctrl+Del` | Futa kipande |
| `Alt+Shift+I`, `Alt+Shift+O` | Ongeza na punguza mwingilio wa kipande |
| `Alt+Shift+U`, `Alt+Shift+L` | Badilisha kipande kuwa herufi kubwa, herufi ndogo |
| `Alt+T` | Panga mistari ya kipande |
| `Alt+H` | Ficha au onyesha kipande |

[Kunakili na kubandika](clipboard.md) kunaeleza ni funguo zipi za kunakili na kubandika hufanya kazi kwenye
terminal ipi.

Kijimenyu cha *Chaguo* hubadilisha tabia ya dirisha hili, kama mwingilio wa kiotomatiki, namba za mistari na
uangaziaji wa sintaksia. Kile ambacho kihariri kipya huanza nacho kimewekwa kwenye ukurasa wa
[Kihariri/Kitazamaji](settings.md#kiharirikitazamaji) wa mipangilio.

## Kutafuta na kubadilisha

`F7` hutafuta maandishi na `Ctrl+F7` huyabadilisha. `Shift+F7` hurudia utafutaji wa mwisho, pamoja na ubadilishaji.

Kisanduku hufunguka na makisio ya unachotafuta: maandishi yaliyowekwa alama ikiwa yako kwenye mstari mmoja, la sivyo
neno lililo chini ya kielekezi.

![Kisanduku cha Badilisha cha kihariri: maandishi ya kutafuta, maandishi mapya, chaguo, mwelekeo, upeo na mwanzo](shots/editor-replace.svg)

- *Tafuta* ni maandishi ya kutafuta. `Down` kwenye mstari huo hufungua historia ya utafutaji wa awali.
- *Mbadala*, wakati wa kubadilisha, ni kile cha kuweka mahali pake.

### Chaguo

- *Herufi kubwa/ndogo* hutofautisha herufi kubwa na ndogo.
- *Maneno kamili tu* huruka mlingano ambao ni sehemu ya neno refu zaidi.
- *Uliza kabla* huuliza kabla ya kila ubadilishaji: *Ndiyo*, *Hapana*, *Zote* kwa huu na kila unaofuata, au *Ghairi*.

### Mahali pa kutafuta

- *Mwelekeo*: *Mbele* kuelekea mwisho wa maandishi, au *Nyuma* kuelekea mwanzo wake.
- *Upeo*: *Kote* hutafuta maandishi yote, *Yaliyochaguliwa* kipande kilichowekwa alama pekee.
- *Mwanzo*: *Upeo wote* huanza mwanzoni mwa upeo, *Kutoka kishale* kwenye kielekezi.

### Kubadilisha

*Sawa* hubadilisha mlingano wa kwanza. *Badilisha zote* hubadilisha kila mmoja, na husema ni wangapi
walibadilishwa. Kila ubadilishaji unaweza kutenduliwa peke yake.

### Upau wa kutafuta

`Ctrl+F` na `Ctrl+R` hufungua upau ndani ya dirisha la kihariri badala ya kisanduku. Hutafuta unapoandika, huangaza
kila mlingano kwenye skrini, na unaweza kutafuta kwa regular expression.

## Nenda kwenye mstari

![Kisanduku cha Nenda kwenye mstari chenye 120, namba iliyoandikwa mwisho, kwenye mstari wake](shots/go-to-line.svg)

`Alt+G` huuliza namba ya mstari na kuweka kielekezi kwenye mstari huo. Mistari huhesabiwa kuanzia 1. Kisanduku
hufunguka na namba uliyoandika mwisho.

## Pambizo

![Kisanduku cha Pambizo za umbizo: pambizo ya kushoto 0, pambizo ya kulia 72 na mwingilio wa aya 4](shots/margins.svg)

*Kihariri > Aya > Pambizo...* huweka namba tatu ambazo uumbizaji wa aya hufanya kazi kati yake. Zinatumika kwa
dirisha hili la kihariri pekee; thamani za kuanzia hutoka kwenye usanidi wa kihariri.

- *Kushoto* ni safu wima ambayo kila mstari huanzia.
- *Kulia* ni safu wima ya mwisho ambayo mstari unaweza kufikia.
- *Aya* ni safu wima ambayo mstari wa kwanza wa aya huanzia.

Ili kuumbiza aya, iwekee alama kama kipande kisha bonyeza `Alt+J` kuipangilia pande zote, `Alt+L` kuiweka kwenye
pambizo ya kushoto, `Alt+R` kwenye pambizo ya kulia, au `Alt+C` kuiweka katikati. Kipande chote kinahesabiwa kama
aya moja.

## Uangaziaji wa sintaksia

Kihariri na kitazamaji hupaka rangi maandishi ya programu, ukurasa wa wavuti, faili ya usanidi na mengine mengi kwa
kile ambacho kila sehemu ni. Faili inapata upakaji rangi upi huamuliwa na jina lake, katika `highlight.ini`, na kwa
hati isiyo na kiendelezi kinachojulikana na mstari wake wa kwanza, kama `#!/bin/sh`: *Chaguo > Hariri faili ya
kuangazia* hufungua faili hiyo kwenye kihariri.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Kila sehemu ni [kinyago cha faili](panels.md#vinyago-vya-faili). Sehemu ya kwanza inayolingana na faili na kutaja
  `lexer` huchagua lugha; faili ambayo hakuna sehemu inaichukua huachiwa Pygments ikisie.
- `lexer` hutaja lugha, kama Pygments inavyoitaja (`python3 -m pygments -L lexers` huorodhesha). `none` haipaki
  rangi chochote; `auto` huiachia Pygments kukisia kutoka kwa jina na maudhui.
- Sehemu pia inaweza kuweka chaguo za kihariri kwa faili hizo, chini ya majina ambayo zina katika sehemu ya
  `[editor]` ya `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`,
  `right_margin`, `line_ending` na nyinginezo. Kila moja hutoka kwenye sehemu ya kwanza inayolingana inayoiweka.
  Maelezo ya pembeni ya faili yenyewe huziorodhesha zote. Faili iliyohaririwa awali hubaki na chaguo ilizoachiwa.

Kwa dirisha moja, *Kihariri > Aina ya faili* (`Ctrl+Shift+H`) huchagua lugha nyingine, na *Kihariri > Chaguo >
Angazia sintaksia* huzima na kuwasha upakaji rangi. Rangi ni za mandhari.
