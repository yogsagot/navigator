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

## Onyesho la kugawanya

*Kihariri > Chaguo > Onyesho la kugawanya* (`Ctrl+Shift+P`, au `‖` kwenye fremu ya chini) huonyesha faili ya Markdown
au HTML iliyoonyeshwa upande wa kulia wa maandishi yake, kama [mwonekano wa alama](viewer.md#kinachoonyeshwa-kwa-namna-maalum)
wa `F3` unavyoonyesha, na kuuweka sawa na unachoandika. Upande ulioonyeshwa hufuata maandishi: kilele chake ni sehemu
ambayo mstari wa kwanza wa maandishi kwenye skrini upo ndani yake. Buruta mstari kati ya pande hizo mbili ili kupanua
upande wowote; kubofya mara mbili huzigawanya sawasawa tena. Kipengee hicho kimefifizwa kwa faili nyingine. Faili
hufunguka tena na mgawanyo kama ulivyouacha.

![Kihariri kwenye faili ya Markdown: maandishi upande wa kushoto, madokezo yaleyale yameonyeshwa upande wa kulia](shots/editor-preview.svg)

## Seva za lugha

Seva ya lugha ni programu inayoelewa lugha moja -- Python, C, Rust, Go, TypeScript na nyinginezo -- na husema
kilicho kibaya katika maandishi wakati yanaandikwa. Wakati *Kihariri > Chaguo > Seva ya lugha* imewashwa, kihariri
hufungua maandishi kwenye seva ya aina ya faili hiyo, huitumia unachoandika, na kuchora mstari chini ya kile seva
inachoripoti. Wakati *Namba za mistari* imewashwa, alama kando ya namba huonyesha mstari: hitilafu, onyo, au dokezo.

Seva pia inajua majina yaliyo kwenye maandishi: kila moja linapofafanuliwa, linapotumika, na ni nini.

| Kitufe | Kinachofanya |
|---|---|
| `Alt+Down` | Nenda kwenye tatizo linalofuata, ukirudi kwa la kwanza; ujumbe wake huonyeshwa ukipita |
| `Alt+Up` | Nenda kwenye lile la kabla |
| `F12` | Nenda mahali ambapo jina lililo kwenye kielekezi linafafanuliwa, ukifungua faili yake ikiwa ni nyingine -- katika mradi, kwenye kichupo cha dirisha la mradi; mahali kadhaa hutolewa kwenye kisanduku |
| `Shift+F12` | Kila mahali ambapo jina lililo kwenye kielekezi linatumika, kwenye kisanduku; chagua kimoja ili kwenda huko |
| `Ctrl+Alt+Left` | Rudi mahali ambapo `F12` au rejeleo la mwisho lilichukuliwa; tena kwa lile la kabla |
| `Ctrl+Shift+I` | Seva inachosema kuhusu jina lililo kwenye kielekezi -- aina yake, nyaraka zake -- kando yake, hadi kitufe kinachofuata |
| `Ctrl+Space` | Majina yanayoweza kuwekwa kwenye kielekezi, kwenye kisanduku chini yake; kuandika hupunguza orodha, `Enter` huweka lililochaguliwa mahali pa jina lililoanzishwa. Jina moja tu huingia mara moja |
| `Ctrl+Shift+Space` | Wito ambao kielekezi kiko ndani yake: vigezo vyake, kile kinachoandikwa kikiwa kimetofautishwa |
| `Ctrl+Alt+L` | Panga maandishi kama seva inavyofanya: mwingilio, nafasi tupu, kukatika kwa mistari. Kukiwa na kipande kimewekwa alama, mistari yake pekee, ikiwa seva inaweza |
| `Shift+F6` | Badilisha jina lililo kwenye kielekezi: huuliza jina jipya, kisha kulibadilisha kila mahali linapotumika |
| `Alt+Enter` | Seva inachopendekeza kufanya hapa -- kurekebisha tatizo lililo chini ya kielekezi, kupanga uingizaji -- kwenye kisanduku; chagua kimoja ili kukifanya |

Kile ambacho haya hubadilisha hubadilishwa kwenye kihariri, kamwe si moja kwa moja kwenye diski: faili ambayo
badiliko linaifikia na haiko wazi hufunguliwa katika dirisha lake lenyewe, maandishi yakibadilishwa na kuachwa bila
kuhifadhiwa, ili uweze kuyatazama na kuyahifadhi -- au kuyatendua hapo, hatua moja kwa kila faili. Ukamilishaji
unaohitaji uingizaji huleta pia, katika hatua ileile ya kutendua.

Baadhi yake huja yenyewe unapoandika: baada ya `.` kisanduku cha majina hufunguka, na baada ya `(` vigezo vya wito
huonyeshwa kando ya kielekezi na kukufuata kutoka kimoja hadi kingine unapoandika koma -- ni herufi zipi hufanya hivi
ni chaguo la seva.

Zote ziko kwenye *Kihariri > Seva ya lugha* na, kwa kubofya kulia kwenye maandishi, kwenye *Zana za seva ya lugha*,
pamoja na *Matatizo...* (`Ctrl+Alt+P`), ambayo huorodhesha kila tatizo kwenye kisanduku cha kuchagua kimoja. Kuweka
kipanya kwenye neno lililochorwa mstari chini pia huonyesha ujumbe wake. `Ctrl+Shift+I` na `Ctrl+Shift+Space` hufikia
Navigator tu katika terminal inayozungumza itifaki ya kibodi ya kitty; mahali pengine tumia menyu.

Chaguo hilo limezimwa kwa kihariri kipya; *Seva ya lugha* katika *Chaguo > Usanidi > Kihariri/Kitazamaji*
huliwasha kwa kila kimoja. Seva ipi huendeshwa kwa faili ipi ni `lsp.ini`, kando ya `navigator.ini`, ambayo
*Chaguo > Hariri faili ya seva za lugha* hufungua:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Kila sehemu ni [kinyago cha faili](panels.md#vinyago-vya-faili); ya kwanza inayolingana na faili huchagua seva.
- `command` ni mstari wa amri wa seva. Tupu, au `none`, humaanisha hakuna seva kwa faili hizo.
- `language` ni jina la lugha kama seva zinavyolijua.
- `roots` hutaja faili au folda zinazoashiria folda ya juu ya mradi, zikitafutwa kuanzia folda ya faili kwenda juu.
  Seva huanzishwa mara moja kwa kila mradi na kushirikiwa na kila faili ndani yake, na husimamishwa dakika moja baada
  ya faili yake ya mwisho kufungwa.

Faili hiyo huorodhesha seva za kawaida: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` na `jdtls`. Si sehemu ya Navigator: sakinisha unazotaka. Ile
ambayo haijasakinishwa husemwa mara moja, faili inapoiomba kwa mara ya kwanza. Faili zilizo kwenye diski pekee
ndizo hufunguliwa kwenye seva; faili iliyo kwenye diski ya mbali au kwenye jalada huhaririwa kama awali.

## Miradi

![Mradi: mti wa folda yake upande wa kushoto, faili mbili kwenye vichupo, na maandishi ya faili ya pili](shots/project.svg)

*Faili > Miradi > Fungua...* huchagua folda kutoka kwenye [mti](trees.md#badilisha-folda) na kuifungua kama
mradi: dirisha la kihariri lenye faili za folda hiyo kwenye mti upande wa kushoto na kichupo kwa kila faili iliyo wazi
juu ya maandishi. Folda inaweza kuwa kwenye diski au popote paneli inapofika, kama seva ya SFTP, jalada au kontena;
faili kutoka diski nyingine huchukuliwa na kurudishwa unapoihifadhi, kama `F4` inavyofanya huko.

| Kitufe au kipanya | Kinachofanya |
|---|---|
| `Enter` au kubofya mara mbili kwenye faili kwenye mti | Ifungue kwenye kichupo, au leta kichupo chake mbele |
| `Enter` kwenye folda, `+`, `-` | Fungua au funga tawi |
| `Alt+F1` | Hamia kati ya mti na maandishi |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Kichupo kinachofuata, kile cha kabla |
| Kubofya kichupo | Onyesha faili yake |
| Kubofya `×` ya kichupo | Kifunge; huuliza kwanza ikiwa maandishi yalibadilishwa |
| Kuburuta kichupo | Kisogeze kwenye utepe |
| Kubofya kulia kwenye kichupo | *Funga*, *Funga yote*, *Funga vyote isipokuwa hiki* |
| Kuburuta mstari kati ya mti na maandishi | Fanya mti kuwa mpana au mwembamba; kubofya mara mbili huurudisha |
| `Ctrl+R`, `Ctrl+H` kwenye mti | Soma mti tena; onyesha au ficha faili za nukta |

Kila kichupo hubaki na kielekezi chake, kipande, alama na kutendua; `F2`, kutafuta na menyu ya *Kihariri* hufanya
kazi kwenye kichupo kinachoonyeshwa. `Ctrl+F2` huhifadhi kila kichupo kilichobadilishwa. Kufunga dirisha huuliza
kuhusu kila faili iliyobadilishwa kwa zamu.

*Faili > Miradi > Orodha...* huorodhesha miradi iliyofunguliwa awali, mipya kwanza, kama orodha ya faili
zilizohaririwa awali inavyofanya (`Space` huibandika, `Delete` huisahau). Mradi hufunguka tena kama ulivyouacha:
vichupo vyake, kile kilichoonyeshwa, mahali pa kila faili, upana wa mti na matawi yake yaliyo wazi. Miradi mitano ya
mwisho iliyofunguliwa pia imeorodheshwa mwishoni mwa menyu ya *Miradi* yenyewe, ikiwa na namba `1` hadi `5`.
