# Operesheni za faili

Kunakili, kuhamisha, kuunda viungo, kugawanya na kusimba hufanya kazi kwenye uteuzi: faili zenye alama za paneli
inayotumika, au faili iliyo chini ya kielekezi wakati hakuna iliyowekwa alama. Nyingi kati yao hufunguka kwenye
folda ya paneli nyingine kama mahali pa kuweka matokeo.

## Kunakili na kuhamisha

`F5` hunakili uteuzi na `F6` hubadilisha jina au huuhamisha. Zote mbili hufungua kisanduku kimoja: mstari
unaosema kwenda wapi, njia za kunakili, na chaguo nne.

![Kisanduku cha Nakili: mahali pa kunakili, la kufanya na faili zilizopo tayari, na chaguo nne](shots/copy.svg)

### Kwenda wapi

Unachoandika kwenye mstari huamua kitakachotokea:

| Unachoandika | Maana yake |
|---|---|
| Folda iliyopo, au jina linaloishia na `/` | Faili huenda kwenye folda hiyo |
| Jina lenye `*` au `?` | Kila faili hubadilishwa jina kwa kinyago hicho, mahali inapoenda |
| Jina lingine lolote, faili moja ikiwa imeteuliwa | Jina jipya la faili |
| Jina lingine lolote, faili kadhaa zikiwa zimeteuliwa | Folda ya kuundwa na kunakiliwa ndani yake |

Kinyago hutumika kwa jina na kiendelezi kando kando: `*.bak` huipa kila faili kiendelezi `bak`. Kinyago kisicho na
nukta hufunika jina zima, kwa hiyo `*` huacha kila jina kama lilivyo.

`F10`, au kitufe cha *Mti*, huchagua folda kutoka kwenye mti. `Down` kwenye mstari hufungua historia ya mahali
ulipowahi kunakili.

### La kufanya na faili zilizopo tayari

| Njia | Inachofanya |
|---|---|
| *Andika juu ya faili zote zilizopo* | Huzibadilisha bila kuuliza |
| *Ongeza kwenye faili zote zilizopo* | Huongeza kila faili mwishoni mwa ile iliyopo tayari |
| *Uliza kabla ya kuandika juu* | Huuliza kwa kila moja. Jibu linaweza kufanywa kuwa la zote zilizobaki |
| *Ruka faili zote zilizopo* | Huziacha kama zilivyo na kunakili nyingine |
| *Sasisha faili za zamani* | Hubadilisha faili tu pale inayonakiliwa ni mpya zaidi |

Inapouliza, *Pa jina* hukuruhusu kuipa nakala jina lingine badala yake.

### Chaguo

- *Kagua nafasi tupu ya diski* husimama kabla ya kunakili wakati lengo lina nafasi ndogo mno.
- *Hifadhi sifa* huweka ruhusa, mmiliki na nyakati kwenye nakala. Kisichoweza kuhifadhiwa huripotiwa; nakala yenyewe
  hukamilika.
- *Fuata viungo* hunakili kile ambacho kiungo kinaelekeza, si kiungo chenyewe.
- *Futa faili chanzo* hufuta asili baada ya kunakiliwa, jambo linalofanya nakala iwe uhamishaji.

Njia na chaguo hukumbukwa hadi utakapotoka kwenye Navigator.

### Wakati inaendelea

Kisanduku cha maendeleo huonyesha kasi na muda uliobaki. *Usuli* hupeleka nakala nyuma ili uendelee kufanya kazi:
asilimia huonekana kwenye upau wa menyu, na kubofya juu yake hurudisha kisanduku. Kama nakala ina swali ikiwa
nyuma, asilimia huonyesha `?` na kusubiri wewe. *Simamisha* huuliza kabla ya kuacha nakala.

Faili zilizonakiliwa hupoteza alama zake; faili zilizorukwa huzibakiza.

`Ctrl+Z` hurudisha nakala nyuma; tazama [Tendua](#tendua).

## Unda folda

`F7` huunda folda kwenye paneli inayotumika. Andika njia kama `a/b/c` ili kuunda kila folda iliyo njiani, au majina
kadhaa yaliyotenganishwa kwa `;` ili kuunda kadhaa.

![Kisanduku cha Unda folda, chenye mstari wa jina](shots/make-directory.svg)

## Kubadilisha jina haraka

`Shift+F6`, au *Faili > Zana za kubadilisha jina > Badilisha jina haraka*, huuliza jina jipya la faili iliyo chini
ya kielekezi katika kisanduku kidogo. Hubadilisha jina la faili moja mahali ilipo; ili kuhamisha faili, au kubadilisha
majina ya kadhaa kwa kinyago, tumia `F6`.

## Kubadilisha majina mengi

`Alt+A`, au *Faili > Zana za kubadilisha jina > Badilisha majina mengi*, hubadilisha majina ya faili zenye alama
kwa kiolezo kimoja. Orodha iliyo nusu ya chini huonyesha kila jina jipya kabla ya chochote kufanywa, na mstari ulio
chini yake husema kilicho kosa wakati jina haliwezi kutumika: jina tupu, jina lenye `/` ndani yake, faili mbili
zilizopewa jina moja, au jina ambalo tayari limechukuliwa.

![Kisanduku cha Badilisha majina mengi: vinyago, tafuta na badilisha, chaguo, kihesabu, na orodha ya majina ya zamani na mapya](shots/multi-rename.svg)

Jina jipya hutengenezwa kwa hatua tatu.

**Vinyago.** *Kiolezo cha jina* hujenga jina na *Kiol. cha kiendelezi* hujenga kiendelezi. Maandishi huchukuliwa
kama yalivyo, na kishikilia nafasi kilicho ndani ya mabano ya mraba hubadilishwa:

| Kishikilia nafasi | Kinasimama badala ya |
|---|---|
| `[N]` | Jina la zamani bila kiendelezi chake |
| `[N3]` | Herufi yake ya tatu |
| `[N2-5]` | Herufi zake za pili hadi ya tano |
| `[N2-]` | Kuanzia herufi ya pili kuendelea |
| `[N2,4]` | Herufi nne kuanzia ya pili |
| `[N-3-]` | Herufi tatu za mwisho |
| `[E]` | Kiendelezi cha zamani, kinachokatwa kwa njia zilezile |
| `[P]` | Jina la folda ambamo faili ipo, linalokatwa kwa njia zilezile |
| `[C]` | Kihesabu, kutoka *Kihesabu*, *Hatua* na *Tarakimu* |
| `[C10+5:3]` | Kihesabu kinachoanza kwa 10, kinaruka kwa 5 na kina tarakimu tatu: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Tarehe na wakati wa kubadilishwa kwa faili |
| `[[]` `[]]` | `[` na `]` |

Kiolezo tupu cha kiendelezi huliacha jina bila nukta.

**Tafuta na badilisha.** *Tafuta* na *Badilisha kwa* hufanya kazi kwenye jina zima lililotengenezwa na vinyago.

- *Regex* huchukulia utafutaji kama regular expression; badiliko linaweza kisha kutumia `\1` kwa kikundi.
- *Herufi kubwa/ndogo* hutofautisha herufi kubwa na ndogo.
- *Linganisho la kwanza tu* hubadilisha linganisho moja katika kila jina, si zote.

**Herufi.** *Bila kubadilika*, *ndogo*, *KUBWA*, *Kubwa Mwanzo wa Neno* au *Wa kwanza tu*.

*Safisha majina* hurekebisha majina kabla ya hatua hizo tatu: baiti zisizo UTF-8 husomwa katika *Ukurasa wa msimbo*
unaouchagua, herufi za udhibiti huwa `_`, na majina ya folda moja yanayotofautiana kwa herufi kubwa/ndogo tu
hupewa namba.

Faili ambayo jina lake linatoka sawa huachwa. Majina yanayobadilishana kati ya faili, `a` kuwa `b` na `b` kuwa
`a`, hubadilishwa ipasavyo.

### Majina yanayohitaji kusafishwa

*Faili > Zana za kubadilisha jina > Chagua majina mabaya* huweka alama kila faili kwenye paneli ambayo jina lake
*Safisha majina* lingebadilisha: jina ambalo si UTF-8 halali, lililoandikwa kwa umbo la Unicode lililogawanywa,
lenye herufi ya udhibiti ndani yake, na majina yanayotofautiana na jingine kwa herufi kubwa/ndogo tu. `Alt+A`
ikiwa *Safisha majina* imeteuliwa kisha huyabadilisha majina yake.

## Kufuta

`F8`, au `Del` wakati mstari wa amri ni tupu, hufuta uteuzi baada ya kuuliza. `Shift+F8`, `Shift+Del` au *Faili >
Futa faili moja* hufuta faili iliyo chini ya kielekezi bila kujali kilichowekwa alama.

![Kisanduku cha Futa kikiuliza kama kufuta faili, chenye chaguo la Futa kwa ndani](shots/erase.svg)

- *Futa kwa ndani* hufuta folda pamoja na kila kitu ndani yake bila kuuliza kuhusu kila moja.
- *Hamisha kwenye Pipa la taka* huonyeshwa wakati [Pipa la taka](drives.md#pipa-la-taka) linatumika. Ikiwa
  haijateuliwa, faili hufutwa moja kwa moja kabisa.

Bila *Futa kwa ndani* unaulizwa kuhusu folda isiyo tupu, na kuhusu faili ambazo huwezi kuziandikia; kila swali
linaweza kujibiwa kwa zote zilizobaki. Ni maswali yapi yanaulizwa hata kidogo huwekwa kwenye ukurasa wa
[Uthibitisho](settings.md#uthibitisho) wa mipangilio.

Ufutaji mrefu unaweza kupelekwa usuli, kama nakala.

## Tendua

`Ctrl+Z`, au *Faili > Tendua operesheni ya faili*, hurudisha nyuma operesheni ya mwisho ya faili, na kuibonyeza
tena hurudisha ile ya kabla yake, hadi hamsini. Husema kitakachofanya na huuliza kwanza.

| Operesheni | Tendua hufanya nini |
|---|---|
| Nakala, `F5` au kubandika | Huondoa kile nakala ilichotengeneza, lakini faili ambazo hakuna kilichozibadilisha tu: kwenye Pipa la taka kwenye diski, kabisa mahali pengine |
| Uhamishaji, `F6` au kukata na kubandika | Huzirudisha faili |
| Kubadilisha jina, `F6`, `Alt+F6`, `Shift+F6` au `Alt+A` | Hurudisha majina ya zamani |
| Kufuta kwenye [Pipa la taka](drives.md#pipa-la-taka) | Hurejesha faili kutoka kwenye Pipa la taka |
| Folda mpya ya `F7` | Huiondoa, ikiwa bado ni tupu |

Faili ambayo nakala au uhamishaji ulibadilisha imepotea kabisa, na swali husema ilikuwa ngapi. Kufuta kabisa, sifa
na viungo haviwezi kurudishwa nyuma, wala nakala au uhamishaji kwenda au kutoka kwenye jalada. Orodha ya operesheni
hudumu hadi Navigator itakapotoka na hushirikiwa na kila dirisha la kidhibiti cha faili. Wakati mstari wa amri
una maandishi, `Ctrl+Z` huachiwa mstari wa amri.

## Sifa za faili

`Alt+E` hubadilisha sifa za uteuzi. Kinachobadilishwa tu ndicho kinachotumika, kwa hiyo faili zinazotofautiana kwa
njia nyingine huhifadhi tofauti zake. *Ndani pia* hutumia badiliko kwa kila kitu kilicho ndani ya folda pia.

![Kisanduku cha Sifa za Faili kwenye ukurasa wake wa Hali: biti za ruhusa, hali ya oktali, mtumiaji, kikundi na tarehe](shots/file-attributes.svg)

- *Hali* ina ruhusa: gridi ya kusoma, kuandika na kuendesha kwa mmiliki, kikundi na wengine, sawa na namba ya
  oktali, mmiliki na kikundi, na tarehe na wakati. Kwenye gridi `R`, `W` na `X` huteua safu nzima.
- *ACL* huorodhesha viingizo vya udhibiti wa ufikiaji zaidi ya hali, na kuviongeza, kuvihariri na kuviondoa.
- *Xattrs* huorodhesha sifa zilizopanuliwa.
- *Bendera* ina bendera za mfumo wa faili, kama zisizobadilika na za kuongeza tu.

Kisanduku kinachoonyesha `?` humaanisha faili zinatofautiana hapo; kiache kama kilivyo ili kuweka kila faili jinsi
ilivyo.

### Viingizo vya ACL

*Ongeza* na *Hariri* kwenye ukurasa wa *ACL* hufungua kiingizo kimoja. *Aina* husema kama kinataja mtumiaji au
kikundi, *Jina* huchagua kipi, na *Ruhusa* ni *Soma*, *Andika* na *Endesha*. *Chaguo-msingi, hurithiwa na faili
mpya* huufanya kiwe kiingizo chaguo-msingi cha folda: kinachoundwa ndani ya folda hukirithi.

### Sifa zilizopanuliwa

*Ongeza* na *Hariri* kwenye ukurasa wa *Xattrs* hufungua sifa moja, *Jina* lake na *Thamani* yake. Thamani ni
maandishi, au `0x` ikifuatiwa na tarakimu za hex, au `0s` ikifuatiwa na base64. Nukuu kuzunguka thamani huiweka
kuwa maandishi.

## Viungo

`Shift+F5` huunda viungo vya uteuzi kwenye folda unayoitaja.

![Kisanduku cha Unda kiungo: mahali kiungo kinapoenda, ishara au kigumu, na chaguo la Kiungo cha uhusiano](shots/links.svg)

- *Kiungo ishara* hutengeneza faili ndogo inayoshika njia ya asili. Kinaweza kuelekeza kwenye folda, na kwenye
  diski nyingine.
- *Kiungo kigumu* huipa faili jina la pili. Hufanya kazi kwa faili tu, na kwenye mfumo mmoja wa faili tu.
- *Kiungo cha uhusiano* huandika njia kulingana na kiungo, kwa hiyo kiungo na asili vinaweza kuhamishwa pamoja.
  Hutumika kwa viungo ishara tu.

*Faili > Viungo* ina zaidi: kuhariri kiungo kinapoelekeza, kufanya viungo viwe husianifu au kamili, kuweka alama
viungo vilivyovunjika, na kuonyesha kila jina alilo nalo faili yenye kiungo kigumu.

### Kubadilisha viungo vinapoelekeza

*Faili > Viungo > Hariri lengo la kiungo* hubadilisha viungo ishara vilivyochaguliwa.

- Kiungo kimoja kikiwa kimechaguliwa, mstari huwa na lengo lake ili ulihariri. *Kiungo cha uhusiano* huandika
  lengo jipya kulingana na kiungo.
- Kadhaa zikiwa zimechaguliwa, *Tafuta* na *Badilisha kwa* hubadilisha sehemu ileile ya kila lengo, jambo ambalo
  mti uliohamishwa unahitaji.

*Fanya kiwe husianifu* na *Fanya kiwe kamili* huandika upya lengo la kila kiungo kilichochaguliwa kwa njia nyingine,
kufikia faili ileile. *Chagua viungo vilivyovunjika* huweka alama kila kiungo kwenye paneli kinachoelekeza
mahali popote: vile vilivyo na alama `!` kwenye orodha wakati haionyeshi aikoni.

### Kila jina la faili

Faili yenye viungo vigumu ina majina kadhaa, labda kwenye folda tofauti. *Faili > Viungo > Onyesha viungo vigumu*
hupata kila jina alilo nalo faili iliyo chini ya kielekezi kwenye mfumo wake wa faili na kuyaorodhesha kwenye
paneli, kama [Tafuta faili](panels.md#tafuta-faili) inavyoorodhesha ilichopata; `Enter` kwenye `..` hurudi. Folda
ambazo huruhusiwi kuzisoma hurukwa, kwa hiyo majina machache kuliko faili inayo yanaweza kupatikana. Safu ya
*Viungo* ya mwonekano wa kina huonyesha faili ina majina mangapi.

## Kugawanya na kuunganisha

*Faili > Gawanya/unganisha* hufanya kazi kwenye faili iliyo chini ya kielekezi, na jina la faili huamua lipi kati
ya hayo mawili hufanya.

### Kugawanya

Faili yoyote ya kawaida hugawanywa katika sehemu zinazoitwa `NAME.001`, `NAME.002` na kadhalika, kwenye folda
unayoitaja.

![Kisanduku cha Gawanya faili: mahali sehemu zinapoenda, ukubwa wa sehemu, na chaguo la faili ya checksum](shots/split.svg)

- *Ukubwa* ni ukubwa wa kila sehemu: idadi ya baiti, au namba ikifuatiwa na `K`, `M` au `G`, kama `100M` au
  `1.44M`.
- *Andika faili ya checksum (.crc)* pia huandika `NAME.crc`, ambayo ina jina, ukubwa na checksum ya faili. Kwa
  hiyo, faili iliyounganishwa inaweza kukaguliwa.

Faili isiyozidi sehemu moja haigawanywi. Total Commander, Double Commander na 7-Zip zinaweza kuunganisha sehemu
hizi.

### Kuunganisha

Kwenye sehemu (`NAME.001`) au kwenye `NAME.crc` ya seti, amri huiunganisha faili tena kwenye folda unayoitaja.
Husoma sehemu kwa mpangilio hadi moja ikose. Kukiwa na faili ya `.crc` pia hukagua matokeo; kama checksum
hailingani, faili huhifadhiwa na unaambiwa.

## Usimbaji wa UU na usimbuaji

Usimbaji wa UU hugeuza faili yoyote kuwa maandishi wazi yanayoweza kutumwa mahali ambapo maandishi tu
yanaruhusiwa.

### Kusimba

`Ctrl+F7` husimba faili iliyo chini ya kielekezi kuwa `NAME.uue`. Faili kubwa huandikwa katika sehemu, faili moja
kwa kila sehemu.

![Kisanduku cha Usimbaji wa UU: faili ya kuandika, viambishi, kiwango cha checksum, mistari kwa sehemu na miisho ya mistari](shots/uu-encode.svg)

- *Viambishi* huongeza mistari kabla ya data: tarehe na wakati wa faili, jedwali la herufi lililotumika, na
  takwimu.
- *Kiwango cha checksum* huongeza checksum ili uharibifu upatikane wakati wa kusimbua: hakuna, ya faili nzima, ya
  kila sehemu, ya kila mstari, au ile ya biti 64.
- *Mistari kwa sehemu* ni mistari mingapi ya data huenda kwenye sehemu moja.
- *Umbizo la faili* huchagua jinsi mistari inavyoisha: kama kwenye DOS, au kama kwenye UNIX.

### Kusimbua

`Ctrl+F8` husimbua faili iliyo chini ya kielekezi kuwa folda unayoitaja. Faili moja inaweza kuwa na faili kadhaa
zilizosimbwa na sehemu zake kwa mpangilio wowote.

- *Kagua faili zilizopo* huuliza kabla ya kubadilisha faili ambayo tayari ipo.
- *Onyesha ujumbe wa hitilafu* huonyesha kila hitilafu iliyopatikana kwenye data.
- *Hifadhi faili zilizoharibika* huandika faili hata data yake ilipoharibika.

## Checksum

Orodha ya checksum ina digest ya kila faili, ili faili zikaguliwe baadaye kwa uharibifu au mabadiliko.

![Kisanduku cha Kokotoa Checksum: algoriti tano, orodha moja au orodha kwa kila faili, na jina la orodha](shots/checksums.svg)

*Faili > Usimbaji > Checksum > Kokotoa* hukokotoa hash ya faili zenye alama, na kila kitu ndani ya folda yenye
alama.

- *Algoriti* ni *MD5*, *SHA-1*, *SHA-256*, *SHA-512* au *BLAKE2b*.
- *Orodha moja kwa faili zote* huandika orodha moja, iliyotajwa kwenye mstari wa *Faili orodha*. *Kila faili
  orodha yake* huandika orodha kando ya kila faili.

*Thibitisha* husoma orodha zenye alama, au orodha iliyo chini ya kielekezi, hukokotoa tena hash ya faili
zinazotajwa nazo na kuripoti ngapi zililingana. Faili zisizolingana, au zinazokosekana, huorodheshwa chini ya
*Matatizo*.

Orodha ni zile ambazo `md5sum`, `sha256sum` na jamaa zao huandika na kukagua, kwa hiyo upande wowote unaweza
kuthibitisha wa mwingine. Algoriti ya orodha hujulikana kwa jina lake, kama `.sha256sum`, `.sha256` au
`SHA256SUMS`, na vinginevyo kwa urefu wa digest zake.

## Usimbaji fiche

*Faili > Usimbaji > Usimbaji fiche* husimba na kusimbua faili kwa GnuPG (`gpg`) au `age`. Programu isiyosakinishwa
hufifishwa.

![Kisanduku cha Simba Faili: programu, kaulisiri au funguo za wapokeaji, na chaguo mbili](shots/encryption.svg)

*Simba fiche* hufanya kazi kwenye faili zenye alama, na kila kitu ndani ya folda yenye alama. Kila faili huandikwa
kando yake kama `NAME.gpg` au `NAME.age`.

- *Programu* ni *GnuPG (gpg)* au *age*.
- *Simba kwenda* *Kaulisiri*, inayoandikwa mara mbili, au *Funguo za wapokeaji*. Wapokeaji hutenganishwa kwa
  nafasi: vitambulisho vya funguo au alama za vidole kwa gpg, funguo au faili za funguo kwa age. *Funguo...*
  huchagua kutoka kwenye funguo za gpg.
- *Deraya ya ASCII* huandika faili zilizosimbwa kama maandishi; gpg huzipa jina `NAME.asc`.
- *Futa asili* huondoa kila faili baada ya nakala yake iliyosimbwa kuandikwa.

*Simbua* hufanya kazi kwenye faili zilizosimbwa zenye alama, au ile iliyo chini ya kielekezi, na huandika kila
moja kando yake kwa jina lake bila mwisho. Kaulisiri huulizwa tu faili inapoihitaji, na mara moja kwa zote.

## Badilisha maandishi

*Faili > Usimbaji > Badilisha maandishi* huandika upya faili za maandishi zenye alama, au ile iliyo chini ya
kielekezi, katika usimbaji mwingine au kwa miisho mingine ya mistari. Kila faili hubadilishwa mahali ilipo.

![Kisanduku cha Badilisha Faili za Maandishi: usimbaji wa kuandika, jinsi ya kusoma faili nyingine, na miisho ya mistari](shots/convert-text.svg)

- *Usimbaji* ni usimbaji ambao faili huandikwa ndani yake.
- *Soma yasiyo UTF-8 kama* ni usimbaji unaodhaniwa kwa faili isiyo UTF-8 na isiyo na alama ya mpangilio wa baiti.
  Bila chaguo lolote, faili kama hiyo huachwa.
- *Miisho*: *Bakiza ya kila mstari*, *LF (Unix)*, *CRLF (DOS, Windows)* au *CR (Mac ya zamani)*.
- *Bakiza nyakati za faili* huipa kila faili iliyoandikwa upya wakati ilioupata.

Faili inayoonekana ya binary, ile ambayo maandishi yake usimbaji ulioteuliwa hauwezi kuandika, na faili kubwa
mno huachwa, na unaambiwa kwa nini. Faili ambayo ingetoka bila kubadilika haiandikwi.

## Fungua kwa

*Faili > Fungua kwa...* hufungua faili iliyo chini ya kielekezi katika programu moja ya eneo-kazi, iliyochaguliwa
kutoka kwenye orodha ya zile zinazoshughulikia aina yake, ya kawaida ikiwa ya kwanza.

- *Programu nyingine* huorodhesha kila programu nyingine iliyosakinishwa.
- *Weka chaguo-msingi* huchagua programu ambayo aina hiyo itafunguka ndani yake kuanzia sasa, na haifungui
  chochote.
- *Amri...* huuliza mstari wa amri wako mwenyewe. `!.!` ndani yake husimama badala ya faili; bila hiyo jina la
  faili huwekwa mwishoni. Amri huendeshwa kwenye kiweko, na kila kiendelezi huweka historia ya amri
  zilizotumika.

Inahitaji `gio` ya eneo-kazi au zana za KDE; tazama *Muunganiko wa eneo-kazi* kwenye ukurasa wa
[Mawasiliano](settings.md#mawasiliano) wa mipangilio. Faili iliyo kwenye seva hupakuliwa kwanza. Kile
ambacho programu hubadilisha hakirudishwi; kile ambacho *Amri...* hubadilisha hurudishwa, amri inapoisha.

`Enter` kwenye faili ambayo hakuna kipengee cha `extensions.ini` kinachoichukua pia huifungua katika programu
ya eneo-kazi, wakati *Peleka faili zingine eneo-kazi* imeteuliwa kwenye ukurasa wa
[Paneli za faili](settings.md#paneli-za-faili).

## Chapisha

`Ctrl+F9`, au *Faili > Chapisha*, huchapisha faili zilizochaguliwa baada ya kuuliza. Huenda kwenye printa ya
mfumo kupitia `lp`, au `lpr` pale ambapo hakuna `lp`, ambazo huchapisha kwenye `$PRINTER` au printa
chaguo-msingi. Folda hurukwa, na kila faili huondolewa alama mara inapokwenda kwenye printa. Kihariri huchapisha
maandishi yake kwa `F8`.
