# Majalada

Navigator huonyesha jalada kama folda: `Enter` kwenye faili ya zip au tar huingia ndani yake, na faili zilizomo
zinaweza kutazamwa na kunakiliwa nje kama zingine zozote. Ukurasa huu unahusu kufungua, kutengeneza na kutoa
majalada.

## Fungua jalada

![Faili ya zip iliyofunguliwa kwenye paneli katika mwonekano wa kina: folda na faili zake zikiwa na ukubwa, ukubwa uliobanwa, uwiano na tarehe, na ukubwa uliobanwa na uwiano wa faili iliyo chini ya kielekezi](shots/open-archive.svg)

`Enter` au `Ctrl+PgDn` kwenye jalada huingia ndani yake; `..` juu yake hutoka tena. `Enter` hulitambua jalada
kwa jina lake: `.zip`, `.tar.gz`, `.7z`, `.deb` na kadhalika. *Faili > Jalada > Fungua jalada*, au `Ctrl+PgDn`,
hufungua faili iliyo chini ya kielekezi kama jalada bila kujali jina lake, ambayo ndiyo njia ya kuangalia ndani ya
maktaba tuli (`.a`), au AppImage, ambayo `Enter` ingeiendesha. Kukiwa na *ENTER hufungua jalada* haijateuliwa
kwenye ukurasa wa [Paneli za faili](settings.md#paneli-za-faili) wa mipangilio, `Ctrl+PgDn` pekee ndiyo hufanya hivyo.

Ndani, `F5` hunakili faili nje. Mahali ambapo umbizo linaweza kubadilishwa, `F8` hufuta faili na faili zinaweza
kunakiliwa ndani pia. Mwonekano wa kina huonyesha ukubwa uliobanwa wa kila faili na ilibanwa kiasi gani.

| Umbizo | Linachohitaji | Linaweza kubadilishwa |
|---|---|---|
| ZIP, TAR, na TAR iliyobanwa kwa gzip, bzip2 au xz | Hakuna | Ndiyo |
| Faili moja iliyobanwa kwa gzip, bzip2, xz au lzma | Hakuna | Faili hiyo moja tu |
| TAR au faili moja iliyobanwa kwa zstd | Programu ya `zstd`, kabla ya Python 3.14 | Ndiyo; faili moja, faili hiyo tu |
| 7Z | 7-Zip (`7z`, `7zz` au `7za`) | Ndiyo |
| RAR | `unrar`, au `7z` au `7zz` ya 7-Zip | Kwa `rar` ya RARLAB tu |
| Vifurushi vya Debian na RPM, CPIO, maktaba tuli (`.a`) | Hakuna | Hapana |
| Picha za SquashFS na AppImage | `unsquashfs`, kutoka squashfs-tools | Hapana |

Programu inapokosekana, `Enter` husema ni ipi ya kusakinisha badala ya kuendesha faili. Jalada lenye nenosiri
huliuliza.

## Jaribu jalada

*Faili > Jalada > Jaribu jalada*, ndani ya jalada, husoma faili zilizochaguliwa na kukagua kila moja, au jalada
zima wakati kielekezi kiko kwenye `..` na hakuna kilichowekwa alama. Faili inayoshindwa ukaguzi hutajwa. *Jaribu
tu* kwenye kisanduku cha [Toa](#toa-faili) hufanya hivyo hivyo kutoka nje.

## Unda jalada

`Shift+F1`, au *Faili > Jalada > Unda jalada*, hupakia uteuzi kwenye jalada jipya.

![Kisanduku cha Unda jalada: jina la jalada, aina yake, ubanaji na chaguo tatu](shots/create-archive.svg)

- *Weka jaladani kwenda* ni jina la jalada. Mstari hufunguka kwenye folda ya paneli nyingine; jina lisilo na
  folda hutengeneza jalada kwenye ile ya sasa. *Mti* huchagua folda kutoka kwenye mti. Jalada likiwa tayari
  lipo, unaulizwa kama kuongeza kwake au kulibadilisha.
- *Aina ya jalada* huchagua umbizo. Mwisho wa jina hufuata aina, na kuandika mwisho huchagua aina. Aina
  inayohitaji programu ambayo hujasakinisha hufifishwa, na mstari ulio juu ya vitufe husema ni ipi.
- *Ubanaji* hubadilisha wakati na ukubwa, kutoka *Hakuna* hadi *Zaidi mno*. Viwango ambavyo umbizo halina hufifishwa;
  TAR ya kawaida haina.
- *Nenosiri* husimba jalada. Linapatikana kwa ZIP na 7Z wakati 7-Zip imesakinishwa, na kwa RAR. Unaombwa
  kuliandika mara ya pili.

Chaguo:

- *Hifadhi njia* huweka folda za kila faili ndani ya jalada, si jina lake peke yake.
- *Hamisha faili* hufuta faili baada ya kuwa ndani ya jalada.
- *Fuata viungo* hupakia kile ambacho kiungo kinaelekeza, si kiungo chenyewe.

## Toa faili

![Kisanduku cha Toa faili: mahali pa kutoa, Toa pamoja na njia ikiwa imeteuliwa, Jaribu tu, na vitufe vya Sawa, Ghairi, Mti na Usaidizi](shots/extract.svg)

`Shift+F2` kwenye jalada, au *Faili > Jalada > Toa jalada*, hulifungua kwenye folda unayoitaja. Ndani ya jalada,
*Toa kwenda* hufungua uteuzi.

- *Toa pamoja na njia* huunda folda za jalada. Bila hiyo kila faili huenda moja kwa moja kwenye folda lengwa.
- *Jaribu tu* hukagua jalada kwa hitilafu na haiandiki chochote.

*Mti* huchagua folda lengwa kutoka kwenye mti.
