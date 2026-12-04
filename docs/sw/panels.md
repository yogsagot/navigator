# Paneli

Kidhibiti cha faili huonyesha paneli mbili kando kwa kando, na kila moja huorodhesha faili za folda moja. Moja
kati yake ndiyo inayotumika: ina upau wa kielekezi, na amri hufanya kazi kwenye faili zake na kwa kawaida hutoa
folda ya paneli nyingine kama mahali pa kuweka matokeo.

![Paneli: folda kwanza, kisha faili zenye ukubwa wake, na mistari mitatu kuhusu faili iliyo chini ya kielekezi](shots/panel.svg)

## Kuzunguka

| Kitufe | Kinafanya nini |
|---|---|
| `Tab` | Nenda kwenye paneli nyingine |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Sogeza kielekezi |
| `Enter` | Ingia kwenye folda au jalada, endesha programu, au fungua faili |
| `Backspace`, `Ctrl+PgUp` | Nenda kwenye folda mzazi |
| `Ctrl+\` | Nenda kwenye folda ya mzizi |
| `Ctrl+R` | Soma folda upya |
| `Alt+Backspace` | Orodhesha folda ulizokuwa ndani yake |
| `Alt+=` | Onyesha folda ile ile kwenye paneli nyingine |
| `Ctrl+U` | Badilishana paneli hizo mbili |

Kuandika herufi huandika kwenye mstari wa amri chini ya paneli; tazama [mstari wa amri](console.md).

Paneli husoma folda yake upya yenyewe kitu kinapobadilika ndani yake.

## Miwonekano

`Ctrl+Y` hupitia miwonekano mitatu ya paneli:

![Paneli katika mwonekano wa kina: jina, ukubwa, sifa na tarehe ya kila faili katika safu wima](shots/panel-detailed.svg)

- *Rahisi*: majina na ukubwa.
- *Kina*: majina pamoja na ukubwa, sifa, mmiliki na tarehe katika safu wima. `Alt+K` huchagua safu wima.
- *Orodha*: majina peke yake, katika safu wima kadhaa.

Katika miwonekano ya rahisi na ya kina, `Left` na `Right` husogeza majina marefu. Katika mwonekano wa kina,
kubofya kichwa cha safu wima hupanga kwa safu hiyo, na kubofya mara ya pili hugeuza mpangilio.

`Ctrl+H` huonyesha au huficha faili fiche, na `Alt+I` huonyesha au huficha mistari iliyo chini ya orodha.

## Kupanga

`Alt+B` huchagua mpangilio wa paneli: kwa jina, kiendelezi, ukubwa, wakati, sifa, mmiliki au aina, kila moja
kwa mwelekeo wowote, au bila kupanga. Folda huorodheshwa kabla ya faili.

## Kuweka alama kwenye faili

Amri hufanya kazi kwenye faili zilizowekwa alama, au kwenye faili iliyo chini ya kielekezi ikiwa hakuna
iliyowekwa alama.

| Kitufe | Kinafanya nini |
|---|---|
| `Ins`, au `Space` wakati mstari wa amri ni tupu | Weka au ondoa alama kwenye faili na ushuke chini |
| `Gray +` | Weka alama kwenye faili zinazolingana na kinyago |
| `Gray -` | Ondoa alama kwenye faili zinazolingana na kinyago |
| `Gray *` | Geuza alama |
| `Ctrl+A` | Weka alama kwenye kila kitu |

Kwa kipanya, kitufe cha kati huweka alama kwenye faili, na kukiburuta huweka alama kwenye kila faili
inayopitwa. `Shift` au `Ctrl` pamoja na kubofya kwa kushoto huweka alama kutoka kwenye kielekezi hadi faili
iliyobofywa.

Mistari iliyo chini ya orodha inasema ni faili ngapi zimewekwa alama na jumla ya ukubwa wake.

## Utafutaji wa haraka

`Ctrl+S` huanza utafutaji kwa jina: andika herufi za kwanza na kielekezi huenda kwenye jina la kwanza
linaloanza nazo. `Ctrl+S` tena huenda kwenye linalofuata. `Esc` humaliza utafutaji; kitufe kingine chochote
huumaliza na kufanya kile ambacho kwa kawaida hufanya, kwa hivyo `Enter` huingia moja kwa moja kwenye folda
iliyopatikana.

## Kunakili kupitia ubao wa kunakili

`Ctrl+C` hunakili uteuzi na `Ctrl+X` huukata; `Ctrl+V` katika folda nyingine huweka faili hapo, ikiuliza kama
zinavyofanya [Nakili na hamisha](file-operations.md#kunakili-na-kuhamisha). `Esc` husahau faili hizo. Vitufe hivi
hufanya kazi kwenye paneli wakati mstari wa amri ni tupu.

## Upande mwingine

Upande usiotumika unaweza kuonyesha kitu kingine mahali pa paneli:

| Kitufe | Kinaonyesha nini |
|---|---|
| `Ctrl+T` | Mti wa folda |
| `Ctrl+Q` | Mtazamo wa haraka wa faili iliyo chini ya kielekezi |
| `Ctrl+L` | [Taarifa](#paneli-ya-taarifa) kuhusu folda, diski na faili iliyo chini ya kielekezi |

Kitufe hicho hicho hurudisha paneli. `Ctrl+F1` na `Ctrl+F2` huficha upande wa kushoto na wa kulia,
`Ctrl+P` huficha upande usiotumika, na `Alt+Left` na `Alt+Right` husogeza kigawanyaji kati ya pande hizo.

`Alt+F12` hubadilisha kwenda safu wima za Miller: mstari wa safu wima nyembamba, moja kwa kila folda njiani,
pamoja na hakikisho la kilicho chini ya kielekezi.

![Safu wima za Miller: folda ya src, folda ya navkit ndani yake na widget.py chini ya kielekezi, na mwanzo wa maandishi ya widget.py](shots/miller.svg)

## Paneli ya taarifa

`Ctrl+L` huweka taarifa kuhusu paneli inayotumika mahali pa paneli nyingine, na `Ctrl+L` tena hurudisha
paneli. Hufuata paneli inayotumika unaposogea:

![Paneli ya taarifa: folda na jumla zake, faili iliyo chini ya kielekezi na aina, ukubwa, nyakati, sifa, mmiliki na viungo vyake, ukubwa wa diski, nafasi tupu na lebo, na kumbukumbu](shots/info-panel.svg)

- jina la folda, na faili ngapi ina na ukubwa wake;
- faili iliyo chini ya kielekezi: aina yake, ukubwa, nyakati, sifa, mmiliki, idadi ya viungo na inode.
  Picha, sauti, video, PDF na programu hupata zaidi: ukubwa wake kwa pikseli, urefu, mikondo, kurasa au
  maktaba ambazo programu inahitaji. Kinachopatikana kwa sauti au video kinahitaji `ffprobe` ya FFmpeg;
- mfumo wa faili ambao folda iko juu yake: ukubwa wake, nafasi tupu, na kifaa au lebo yake. Kwenye seva,
  seva na jinsi muunganisho unavyofanywa; kwenye jalada, jalada lenyewe;
- kumbukumbu ya kompyuta, kile ambacho programu bado zinaweza kutumia, na kile ambacho Navigator yenyewe
  inachukua;
- faili ya taarifa ya folda, `DirInfo` au `File_ID.DIZ`, ikiwa ipo.

Kunapokuwa na zaidi ya kinachotosha, `Tab` huhamisha kibodi ndani yake ili kuisogeza kwa mishale, `PgUp` na
`PgDn`; gurudumu la kipanya pia huisogeza. Ukurasa wa [Paneli ya taarifa](settings.md#paneli-ya-taarifa) katika
mipangilio huchagua mistari inayoonyeshwa.

## Kidhibiti cha faili zaidi ya kimoja

`Ctrl+F3` hufungua dirisha jingine la kidhibiti cha faili. Tazama [Madirisha](windows.md) kwa kuhama kati ya
madirisha.

## Vinyago vya faili

Visanduku kadhaa huchukua kinyago cha faili. Kinyago ni mchoro mmoja au zaidi uliotenganishwa kwa `;`, ambapo
`*` humaanisha maandishi yoyote na `?` herufi yoyote moja. Mchoro unaoanza na `-` huondoa unacholingana nacho,
na mchoro wa mwisho unaolingana na jina ndio huamua: `*;-*.bak` ni kila faili isipokuwa nakala za akiba.

## Chaguo za paneli

`Alt+S`, au *Paneli > Sanidi paneli*, huweka jinsi paneli inayotumika inavyoorodhesha faili zake. Chaguo hizo
hizo kwa kila paneli mpya ziko kwenye ukurasa wa *Chaguo-msingi za paneli* wa [mipangilio](settings.md#chaguo-msingi-za-paneli).

- *Panga kwa* huchagua mpangilio: kwa jina, kiendelezi, ukubwa, wakati, sifa, mmiliki au aina, au bila kupanga.
  *Geuza mpangilio* huugeuza.
- *Ukubwa wa folda* huhesabu ukubwa wa kila folda na kuuonyesha.
- *Faili ya sasa*, *Faili zilizochaguliwa*, *Jumla* na *Nafasi tupu* huchagua mistari inayoonyeshwa chini ya
  orodha.
- *Angazia faili* hupaka faili rangi kwa aina yake.
- *Inayoendeshwa kwanza* na *Majalada kwanza* huorodhesha faili hizo kabla ya nyingine.
- *Kiolezo* hupunguza paneli kwa faili zinazolingana na [kinyago](#vinyago-vya-faili).

## Kichujio

`Alt+Del`, au *Paneli > Uteuzi > Kichujio cha kina*, huchagua faili ambazo paneli inaonyesha kwa viendelezi
vyake. Kisanduku huorodhesha `*` na kinyago kimoja kwa kila kiendelezi kilichopo kwenye folda.

![Kisanduku cha Kichujio: kinyago kimoja kwa kila kiendelezi kwenye folda, viwili vimewekwa alama](shots/filter.svg)

- `Space` au `Ins` huweka alama kwenye kinyago na kuendelea kinachofuata. `+` huweka alama kwa vyote, `-`
  hakuna, na `*` hugeuza alama.
- *Tazama* hufanya paneli ionyeshe vinyago vilivyowekwa alama, au kile kilicho chini ya kielekezi ikiwa hakuna
  kilichowekwa alama.
- *Ficha* hufanya paneli viache nje.
- *Funga* hufunga kisanduku. Hubaki wazi baada ya *Tazama* na *Ficha*, ili uendelee kuchagua.

Kuchagua `*` huonyesha kila kitu tena.

## Tafuta faili

`Alt+F7`, au *Faili > Tafuta*, hutafuta faili kwa jina na kwa kilichomo ndani yake.

![Kisanduku cha Tafuta: kinyago cha faili, maandishi ya kutafuta, chaguo na wigo](shots/find-file.svg)

- *Kiolezo* ni majina yapi ya kutafuta. Neno rahisi lisilo na `*` wala nukta hupata kila jina linaloanza nalo.
- *Tafuta* (maandishi ya kutafuta) hupunguza utafutaji kwa faili zenye maandishi hayo. Liache tupu ili kutafuta
  kwa jina peke yake.

### Chaguo

- *Utafutaji wa kina* pia hutumia mipaka iliyowekwa kwa kitufe cha *Kina*.
- *Herufi kubwa/ndogo* hutofautisha herufi kubwa na ndogo katika maandishi.
- *Utafutaji wa ndani* hutafuta pia katika folda ndogo.
- *Maneno kamili* huruka maandishi ambayo ni sehemu ya neno refu zaidi.
- *Usemi wa kawaida (regex)* husoma maandishi kama usemi wa kawaida, unaolinganishwa kuvuka mistari.

### Wigo

- *Diski nzima* hutafuta diski nzima ambayo paneli iko juu yake.
- *Folda ya sasa* hutafuta folda ya paneli.
- *Hifadhi zote* hutafuta kila diski.

### Matokeo

Faili zilizopatikana huorodheshwa kwenye paneli, yenye kichwa *Tafuta:* na kinyago. Unaweza kuzitazama,
kuzihariri, kuzinakili na kuzifuta humo kama faili nyingine yoyote; mstari ulio chini ya paneli unasema kila
moja iko kwenye folda gani. `Enter` kwenye `..` hurudi kwenye folda uliyotafutia.

### Utafutaji wa kina

Kitufe cha *Kina* huweka mipaka inayotumika wakati *Utafutaji wa kina* umeteuliwa:

- *Tarehe ni baada ya* na *Tarehe ni kabla ya* hupunguza faili kwa wakati zilipobadilishwa. Tarehe huandikwa
  mwaka-mwezi-siku, kama `2026-01-31`.
- *Ukubwa ni zaidi ya* na *Ukubwa ni chini ya* hupunguza kwa ukubwa.
- *Aina* hupunguza kwa faili zinazoendeshwa, viungo vya ishara, faili fiche, faili za kusoma tu, au viungo
  vilivyovunjika.

*Safisha zote* huondoa kila kikomo.

### Badilisha ndani ya faili

`Alt+Shift+F7` hufungua kisanduku kile kile chenye mstari mmoja zaidi, *Badilisha kwa*. Hupata faili kwa njia
ile ile na kubadilisha maandishi katika kila moja.

## Unda faili ya orodha

`Alt+L`, au *Paneli > Unda faili ya orodha*, huandika majina ya faili zilizowekwa alama kwenye faili ya
maandishi.

![Kisanduku cha Unda faili ya orodha: jina la orodha, kitendo kwa kila faili na chaguo mbili](shots/make-list.svg)

- *Jina faili* ni faili ya kuandika. Ikiwa tayari ipo, unaulizwa kama uibadilishe au uongeze mwishoni mwake.
- *Kitendo*, kikijazwa, hugeuza orodha kuwa hati: mstari mmoja kwa kila faili, jina la faili likiwekwa ndani
  ya maandishi unayotoa. Mistari kadhaa kwa kila faili hutenganishwa kwa `;`.
- *Hifadhi njia kwenye faili ya orodha* huandika njia nzima ya kila faili, si jina lake peke yake.
- *Amua otomatiki haja ya njia* huandika njia kwa faili ambayo haiko kwenye folda ya faili ya orodha yenyewe
  tu.

Katika kitendo, hivi vinasimama badala ya sehemu za jina la kila faili:

| Unaandika | Inakuwa |
|---|---|
| `!` | Jina bila kiendelezi chake |
| `.!` | Kiendelezi, pamoja na nukta yake |
| `!\` | Folda ya faili, inayoishia na `/` |
| `!/` | Folda ya faili, bila `/` ya mwisho |
| `!!` | `!` moja |

Kitendo kisicho na lolote kati ya hivi huongezewa jina la faili mwishoni: `cp` inakuwa `cp jina`.

## Chagua kundi

`Gray +` huweka alama kwenye faili za paneli zinazolingana na [kinyago cha faili](#vinyago-vya-faili), na `Gray -`
huziondolea alama. Pia ni *Chagua kundi* na *Ondoa chaguo la kundi* kwenye menyu ya *Paneli*.

![Kisanduku cha Chagua, chenye kinyago cha faili na chaguo la Kiolezo cha kuacha](shots/select-group.svg)

*Kiolezo cha kuacha* hugeuza kinyago: faili ambazo hakilingani nazo ndizo huwekewa au kuondolewa alama.

## Usanidi wa safu wima

`Alt+K`, au *Paneli > Sanidi safu wima*, huchagua kinachoonyeshwa na mwonekano wa kina kando ya kila jina:
*Ukubwa*, *Sifa*, *Viungo*, *Mmiliki* na *Tarehe*.

![Kisanduku cha Usanidi wa safu wima, chenye Ukubwa na Tarehe zimeteuliwa](shots/columns-setup.svg)

- *Sawa* huonyesha safu wima zilizoteuliwa.
- *Fupi* huonyesha majina peke yake.
- *Kamili* huonyesha kila safu wima isipokuwa *Viungo*.

Safu wima ambazo paneli mpya huanza nazo ziko kwenye ukurasa wa [Safu wima](settings.md#safu-wima) wa mipangilio.

## Tafuta nakala

*Paneli > Tafuta nakala* hutafuta chini ya folda ya paneli faili zenye maudhui yaleyale na kuziorodhesha
kwenye paneli, kama utafutaji unavyofanya.

![Kisanduku cha Tafuta nakala: kinyago cha faili cha picha, ukubwa wa chini, na Tafuta katika folda ndogo imeteuliwa](shots/find-duplicates.svg)

- *Kiolezo* huchagua faili zipi zinalinganishwa.
- *Ukubwa wa chini* huacha nje faili ndogo zaidi.
- *Tafuta katika folda ndogo* hutafuta pia katika folda zilizo chini.

Makundi yanayopoteza nafasi nyingi zaidi huja kwanza, na faili za kundi hubaki pamoja bila kujali paneli
imepangwa vipi. Hakuna kinachowekwa alama: weka alama kwenye nakala usizotaka na uzifute kwa `F8`. Viungo vya
ishara huruka, na majina mawili ya kiungo kigumu ya faili moja hayahesabiwi kuwa nakala.

## Amri ya kuweka kwenye paneli

`Alt+Y`, au *Paneli > Amri ya kuweka kwenye paneli*, huendesha amri ya ganda kwenye folda ya paneli na
kuorodhesha faili inazochapisha, jina moja la faili kwa mstari, kama orodha ya paneli. Ni kwa amri zinazojibu
"faili zipi?":

![Kisanduku cha Amri ya kuweka kwenye paneli chenye git ls-files --modified kimeandikwa](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Mstari wa amri unaoanza na `|` hufanya vivyo hivyo bila kisanduku.

## Historia ya folda

`Alt+BkSp`, au *Paneli > Historia ya folda*, huorodhesha folda ambazo paneli zimekwenda, ya mwisho kwanza.
*Nenda* hufungua ile iliyo chini ya kielekezi kwenye paneli inayotumika, na *Futa rekodi* huiondoa kwenye
orodha.

![Kisanduku cha Historia ya folda: folda saba, ya mwisho kutembelewa kwanza, na vitufe vya Nenda, Futa rekodi na Ghairi](shots/directory-history.svg)

## Kukumbuka folda

*Paneli > Kumbuka kwa folda hii* hubakiza mpangilio wa kupanga, mwonekano na kiolezo cha faili ambavyo paneli
inaonyesha sasa, na kuvitumia kila wakati paneli iko kwenye folda hiyo. *Pia kwa folda zake ndogo* huonyesha
kila folda iliyo chini kwa njia ile ile, isipokuwa moja ikikumbukwa yenyewe.

*Orodha ya folda zinazokumbukwa* huonyesha folda zinazokumbukwa. `Enter` huenda kwenye moja, na `Del` huisahau.
