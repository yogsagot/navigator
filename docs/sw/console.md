# Mstari wa amri na kiweko

Chini ya paneli kuna mstari wa amri, na nyuma ya madirisha kuna kiweko: terminal ambamo ganda lako huendeshwa.

## Mstari wa amri

Chochote unachoandika wakati paneli ina kibodi huenda kwenye mstari wa amri. `Enter` huiendesha kwenye ganda, katika
folda ya paneli inayotumika, na matokeo huonekana kwenye kiweko.

![Mstari wa amri wenye 'cat s' iliyoandikwa na orodha ya majina mawili yanayoikamilisha](shots/completion.svg)

| Kitufe | Kinachofanya |
|---|---|
| `Enter` | Endesha amri |
| `Ctrl+Enter` | Weka jina la faili iliyo chini ya kielekezi kwenye mstari |
| `Ctrl+E`, `Ctrl+X` | Rudisha amri iliyotangulia na inayofuata |
| `Tab` | Kamilisha neno linaloandikwa, mstari ukiwa na maandishi |
| `Esc` | Futa mstari |

Mstari ukiwa na maandishi, `Left`, `Right`, `Home` na `End` huuhariri. `Enter` kwenye programu iliyo kwenye paneli
huiendesha.

Baada ya amri, paneli husoma folda zake tena, na paneli inayotumika hufuata ganda ikiwa amri ilibadilisha folda.

## Kiweko

`Ctrl+O` huficha madirisha na kuonyesha kiweko; `Ctrl+O` tena huyarudisha. Madirisha yakiwa yamefichwa, vitufe
huenda kwenye ganda, au kwenye programu inayoendeshwa ndani yake.

![Kiweko: amri mbili zilizoandikwa kwenye kielekezi cha ganda, ls -l na git status --short, pamoja na matokeo yake, na mstari wa amri chini](shots/console.svg)

`Shift+PgUp` na `Shift+PgDn` hurudisha nyuma kupitia kile ambacho kiweko kimeonyesha, na `Shift+Up` na `Shift+Down`
husogeza mstari mmoja.

Programu inapoendeshwa kwenye kiweko hupokea kila kitufe, ikiwemo `F1` na `F10`; toka kwenye programu kwa njia yake
yenyewe kwanza.

## Amri katika dirisha

Amri inaweza kuendeshwa katika dirisha lake lenyewe, kando ya paneli, badala ya kiweko. Anza mstari wa amri
kwa `&`, au bonyeza `Shift+Enter` badala ya `Enter`.

![Ganda la mbali katika dirisha lenye kichwa ssh backup@files.example.org: salamu ya seva na amri ya df pamoja na matokeo yake](shots/command-window.svg)

Programu iliyo kwenye dirisha hupokea kila kitufe isipokuwa vile vinavyoleta dirisha lingine mbele. Inapoisha dirisha
huhifadhi matokeo yake na kichwa chake husema jinsi ilivyoisha; `Esc` au `Enter` hulifunga. Kulifunga dirisha
programu ikiendelea huisimamisha programu.

*Vifaa > Ganda la mbali* hufungua ganda kwenye seva, ndani ya kontena au kwenye kifaa katika dirisha kama hilo.

## Tekeleza amri

*Faili > Tekeleza amri ya mfumo* huuliza amri kwenye mstari unaoshiriki historia na mstari wa amri.

- *Katika dirisha* huiendesha katika dirisha lake lenyewe, si kwenye kiweko.
- *Imekuzwa* hufungua dirisha hilo juu ya eneo-kazi lote.
- *Modali* hushikilia kibodi kwenye dirisha hilo hadi lifungwe.

## Historia ya amri

`Alt+F8`, au *Vifaa > Historia ya amri*, huorodhesha amri ulizoandika, mpya ikiwa ya mwisho.

![Kisanduku cha Historia ya amri: amri sita, ya kwanza ikiwa imewekwa alama ya kuhifadhiwa, na vitufe vya Endesha, Ondoa, Hariri, Futa na Ghairi](shots/command-history.svg)

- *Endesha*, au `Enter`, huendesha amri iliyo chini ya kielekezi.
- *Ondoa* huiweka kwenye mstari wa amri bila kuiendesha.
- *Hariri* huibadilisha katika kisanduku; amri iliyobadilishwa huwa mpya zaidi.
- *Futa*, au `Del`, huiondoa kwenye historia.

Kuandika kwenye orodha huenda kwenye mstari wa *Chuja* ulio juu yake, na orodha huonyesha tu amri zenye maandishi hayo, kwa herufi zozote kubwa au ndogo; `Esc` huufuta, na *X* kando yake pia.

*Vifaa > Utafutaji wa historia usio kamili*, `Alt+Shift+F8`, hutafuta amri zilizoandikwa hapa na kwenye ganda kwa `fzf`.

## Historia za faili

`Alt+PgDn` huorodhesha faili zilizotazamwa awali na `Alt+PgUp` faili zilizohaririwa awali; ni *Historia ya Kutazama Faili* na
*Historia ya Kuhariri Faili* kwenye menyu ya *Vifaa*. *Fungua* hufungua tena faili iliyo chini ya kielekezi, na *Futa rekodi*
huiondoa kwenye orodha.
