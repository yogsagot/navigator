# Git

Programu-jalizi ya git inaleta git kwenye Navigator: hali ya kila faili na tawi kwenye paneli, na zana za git za
PyCharm -- historia ya hazina pamoja na matawi yake, dirisha la kuweka stage na kufanya commit ya mabadiliko, na
kisanduku cha matawi. Inafanya kazi kwenye hazina ambamo paneli inayotumika iko, na inaendesha amri ya `git` yenyewe,
kwa hiyo inahitaji git iliyosakinishwa tu.

| Amri | Kitufe | Inachofungua |
|---|---|---|
| `Vifaa > Programu-jalizi > Git > Log` | `Ctrl+Shift+G` | [Log](#log) |
| `Vifaa > Programu-jalizi > Git > Commit...` | `Alt+Shift+G` | [Dirisha la Commit](#dirisha-la-commit) |
| `Vifaa > Programu-jalizi > Git > Matawi...` | `Ctrl+Shift+B` | [Matawi](#matawi) |

Kitufe ambacho programu-jalizi nyingine au njia zako za mkato tayari zinatumia kinaachwa huru;
`Chaguo > Usanidi > Njia za mkato` inaorodhesha vitufe vya madirisha chini ya *Git log* na *Git commit*. Nje ya hazina amri zimefifia, na menyu
inasema kwa nini. Menyu ya kubofya kulia ya faili kwenye paneli (chini ya *Programu-jalizi*) ina *Git: historia ya
faili hii*, inayofungua Log ya faili hiyo peke yake.

## Log

Matawi yako upande wa kushoto: *Matawi yote*, lile lililo checkout (*HEAD*), ya ndani, ya mbali kulingana na remote,
na tagi. `Enter` kwenye moja huonyesha historia yake.

Commit ziko upande wa kulia, mpya zaidi kwanza, kila moja na grafu ya commit, matawi na tagi zilizo kwake, mada yake,
mwandishi, tarehe na hash fupi. Unachoandika huenda kwenye mstari wa *Chuja* ulio juu yake, unaobakiza commit ambazo
mada, mwandishi au hash yake ina kila neno lililoandikwa. Log husoma commit nyingi kama `Chaguo > Mipangilio > Git`
inavyosema (1000 mwanzoni).

Chini ya commit kuna ile iliyo chini ya kielekezi (hash yake, mwandishi, tarehe na ujumbe wake wote) na faili ilizobadilisha.
`Enter` au `F3` kwenye faili huionyesha kando ya toleo lake kabla ya commit.

| Kitufe | Kinachofanya |
|---|---|
| `Tab`, `Shift+Tab` | Kusogea kati ya matawi, commit na faili |
| `Enter` | Kwenye tawi, onyesha historia yake; kwenye commit, nenda kwenye faili zake; kwenye faili, onyesha mabadiliko yake |
| `F3` | Faili iliyo chini ya kielekezi kando ya toleo lake kabla ya commit |
| `Ctrl+A` | Historia ya kila tawi |
| `Ctrl+R` | Soma hazina tena |
| `Esc` | Funga dirisha |

## Dirisha la Commit

Mabadiliko kwenye mti wa kazi, chini ya *Migongano*, *Zimewekwa stage*, *Mabadiliko* na *Hazifuatiliwi*, kila faili
na herufi ambayo paneli huipa: `M` imebadilishwa, `A` imeongezwa, `D` imefutwa, `R` imebadilishwa jina, `?`
haifuatiliwi, `U` iko kwenye mgongano. Faili iliyobadilishwa katika kilichowekwa stage na pia baada yake huorodheshwa
mara mbili.

| Kitufe | Kinachofanya |
|---|---|
| `Space`, `Ins` | Weka stage faili iliyo chini ya kielekezi, au iondoe kwenye stage ikiwa imewekwa; kwenye kichwa cha kikundi, kikundi kizima. Kuweka stage faili iliyo kwenye mgongano huiwekea alama ya kutatuliwa |
| `Gray +`, `Gray -` | Weka stage kila badiliko, ondoa kila kitu kwenye stage |
| `Enter`, `F3` | Faili kando ya toleo lake lingine: faili iliyowekwa stage kando ya ile ya HEAD, nyingine kando ya kilichowekwa stage |
| `F4` | Hariri faili |
| `Ctrl+Enter` | Fanya commit |
| `Ctrl+R` | Soma mti wa kazi tena |

Andika ujumbe kwenye mstari wa *Ujumbe*, au wote katika kihariri cha Navigator kwa *Ujumbe...*: uhifadhi hapo, na
dirisha linauchukua tena. Weka alama kwenye *Rekebisha* ili kubadilisha commit ya mwisho badala ya kufanya mpya; ujumbe
mtupu basi hujazwa na ule wa commit ya mwisho. *Commit* imefifia hadi kitu kiwekwe stage na kuwe na ujumbe.
*Rudisha...* hurudisha nyuma mabadiliko ya faili iliyo chini ya kielekezi (au ya kikundi kizima, kwenye kichwa chake)
baada ya kuuliza; faili ambazo git haifuatilii huachwa.

Dirisha husoma mti wa kazi tena kila mara Navigator inapohifadhi faili au inapomaliza kunakili, kuhamisha au kufuta.

Programu-jalizi nyingine zinaweza kuongeza njia za kuandika ujumbe kwenye menyu ya *Git* ya dirisha: *Pendekeza ujumbe
(Msaidizi)...* ya programu-jalizi ya assistant huandika ujumbe kutokana na kilichowekwa stage.

## Matawi

Kisanduku cha matawi: lile lililo checkout ndilo kichwa chake, kisha *Tawi jipya...*, *Checkout tagi au toleo...*,
matawi ya ndani na yale ya mbali. Kuchagua tawi hufungua kinachoweza kufanywa nalo:

- *Checkout* hubadilisha kwenda kwake. Tawi la mbali huwekwa checkout kama tawi jipya la ndani linalolifuata.
- *Tawi jipya kutoka...* huunda tawi linaloanzia hapo na kuliweka checkout.
- *Unganisha na la sasa* huliunganisha kwenye tawi lililo checkout. Unganisho likisimama kwa sababu ya migongano,
  kisanduku husema hivyo: itatue, weka stage faili kwenye dirisha la Commit na ufanye commit.
- *Badilisha jina...* hubadilisha jina la tawi la ndani.
- *Futa* hufuta tawi la ndani baada ya kuuliza. Tawi ambalo commit zake haziko kwenye tawi lingine lolote hufutwa tu
  baada ya swali la pili.

Git inapokataa (kwa mfano, mabadiliko kwenye mti wa kazi ambayo checkout ingeyaandika juu), ujumbe wake yenyewe
huonyeshwa. Baada ya kila badiliko, paneli na madirisha ya programu-jalizi yaliyo wazi husoma hazina tena.

## Hali kwenye paneli

Katika mti wa kazi wa git, kila faili na saraka ambayo paneli inaorodhesha huishia kwa herufi, katika rangi za vipengee
vya *VCS* vya `Chaguo > Rangi`:

| Herufi | Maana |
|---|---|
| `M` | Imebadilishwa |
| `A` | Imeongezwa (imewekwa stage) |
| `D` | Imefutwa |
| `R` | Imebadilishwa jina au imenakiliwa |
| `?` | Haifuatiliwi |
| `!` | Inapuuzwa |
| `U` | Haijaunganishwa: mgongano wa kutatua |

Saraka huchukua herufi yenye nguvu zaidi ya kilichobadilika chini yake (`U`, kisha `M`, `D`, `R`, `A`, `?`); faili
inayopuuzwa haisemi chochote kuhusu saraka yake. Kichwa cha paneli hutaja tawi, pamoja na jinsi lilivyo mbele na nyuma
ya upstream yake (`main ↑2↓1`; HEAD iliyotenganishwa huonyesha commit yake), na kidokezo cha kichwa husema vivyo hivyo
kwa maneno. Tawi hupisha kabla njia haijakatwa fupi mno kusomeka.

Git husomwa baada ya kila orodha, kwenye uzi wa programu-jalizi yenyewe, kwa hiyo `git status` ya polepole kamwe
haizuii paneli. *Onyesha upya paneli otomatiki* ikiwa imewashwa (`Chaguo > Kidhibiti faili > Usanidi`), `git add` au
`git commit` iliyofanywa nje ya Navigator huonekana mara moja. Diski ya ndani pekee ndiyo husomwa, kamwe si jalada wala
orodha ya *Tafuta:*.

## Mipangilio

`Chaguo > Mipangilio > Git`:

| Mpangilio | Kinachofanya |
|---|---|
| *Commit zinazosomwa kwa mara moja* | Ni commit ngapi Log husoma |
| *Chora grafu ya commit* | Grafu kando ya mada |
| *Fungua Log kwenye matawi yote* | Log huanza kwenye historia ya kila tawi, vinginevyo kwenye tawi lililo checkout |
| *Hali ya Git* | Herufi ya kila faili na tawi kwenye paneli ([Hali kwenye paneli](#hali-kwenye-paneli)) |
