# Arşîv

Navigator arşîvekê wekî peldankekê nîşan dide: `Enter` li ser pelekî zip an tar diçe hundirê wî, û pelên di wî de
mîna yên din têne nîşandan û kopîkirin derve. Ev rûpel li ser vekirin, çêkirin û derxistina arşîvan e.

## Arşîvekê veke

![Pelekî zip di panelê de di dîtina berfireh de vekirî: peldank û pelên wî bi mezinahî, mezinahiya pakkirî, rêje û dîrokê, û mezinahiya pakkirî û rêjeya pelê li binê nîşankerê](shots/open-archive.svg)

`Enter` an `Ctrl+PgDn` li ser arşîvekê diçe hundirê wî; `..` li serê wî dîsa derdixe. `Enter` arşîvekê ji navê
wî nas dike: `.zip`, `.tar.gz`, `.7z`, `.deb` û yên wekî wan. Pel > Arşîv > *Arşîvê veke*, an `Ctrl+PgDn`, pelê
li binê nîşankerê wekî arşîv vedike çi navê wî be; bi vî awayî mirov dikare li hundirê pirtûkxaneyeke statîk
(`.a`) an AppImage-ekê binêre, ya ku `Enter` dixebitîne. Dema vebijarka *ENTER arşîvê vedike* li rûpela [Panelên
pelan](settings.md#panelên-pelan) a mîhengan nehatibe nîşankirin, tenê `Ctrl+PgDn` vedike.

Di hundir de, `F5` pelan derdixe derve. Li cihê ku format dikare were guhertin, `F8` pelan jê dibe û pel jî
dikarin werin kopîkirin nav. Dîtina berfireh mezinahiya pakkirî ya her pelî û qasê pakkirinê nîşan dide.

| Format | Çi lazim e | Dikare were guhertin |
|---|---|---|
| ZIP, TAR, û TAR a bi gzip, bzip2 an xz pakkirî | Tiştek | Erê |
| Pelekî tenê bi gzip, bzip2, xz an lzma pakkirî | Tiştek | Tenê ew yek pel |
| TAR an pelekî tenê bi zstd pakkirî | Bernameya `zstd`, beriya Python 3.14 | Erê; pelekî tenê, tenê ew pel |
| 7Z | 7-Zip (`7z`, `7zz` an `7za`) | Erê |
| RAR | `unrar`, an `7z` an `7zz` a 7-Zip | Tenê bi `rar` a RARLAB |
| Pakêtên Debian û RPM, CPIO, pirtûkxaneyên statîk (`.a`) | Tiştek | Na |
| Wêneyên SquashFS û AppImage | `unsquashfs`, ji squashfs-tools | Na |

Dema bernameyek kêm be, `Enter` dibêje kîjan were sazkirin li şûna ku pelê bixebitîne. Arşîva bi şîfre şîfreyê
dipirse.

## Arşîvekê biceribîne

Pel > Arşîv > *Arşîvê biceribîne*, di hundirê arşîvekê de, pelên hilbijartî heta dawiyê dixwîne û her yekê
kontrol dike, an jî tevahiya arşîvê dema nîşanker li ser `..` be û tiştek nîşankirî tune be. Pelê ku kontrolê derbas
nake bi nav tê gotin. *Tenê ceribîne* di qutiya [Derxe](#pelan-derxe) de heman tiştî ji derve dike.

## Arşîvekê biafirîne

`Shift+F1`, an Pel > Arşîv > *Arşîv biafirîne*, hilbijartinê di arşîveke nû de dipakijîne.

![Qutiya Arşîv biafirîne: navê arşîvê, cureyê wî, givaştin û sê vebijark](shots/create-archive.svg)

- *Arşîv bo* navê arşîvê ye. Rêz li peldanka panela din vedibe; navê bê peldank arşîvê di ya heyî de çêdike.
  *Dar* peldankê ji darekê hildibijêre. Heke arşîv jixwe li wir be, tê pirsîn ka li wî zêde bibe an li ser wî
  were nivîsandin.
- *Cureyê arşîvê* formatê hildibijêre. Dawiya navê li pey cureyê diguhere, û nivîsandina dawiyekê cureyê
  hildibijêre. Cureyê ku bernameyek ne sazkirî dixwaze gewr e, û rêza li jor bişkojkan dibêje kîjan e.
- *Givaştin* dem û mezinahiyê li hev diguherîne, ji *Tune* heta *Ultra*. Asteyên ku format nîne gewr in; TAR-a sade
  tu astê nîne.
- *Şîfre* arşîvê şîfre dike. Ji bo ZIP û 7Z dema 7-Zip sazkirî be, û ji bo RAR heye. Ji te tê xwestin ku
  wê cara duyem jî binivîsî.

Vebijark:

- *Rêçan bihêle* peldankên her pelî di hundirê arşîvê de dihêle, ne tenê navê wî.
- *Pelan bar bike* pelan piştî ku ketin arşîvê jê dibe.
- *Girêdanan bişopîne* tiştê ku girêdan nîşan dide dipakijîne, ne girêdanê bi xwe.

## Pelan derxe

![Qutiya Pelan derxe: li ku derxe, Bi rêçan derxe nîşankirî, Tenê ceribîne, û bişkojkên OK, Betal, Dar û Alîkarî](shots/extract.svg)

`Shift+F2` li ser arşîvekê, an Pel > Arşîv > *Arşîvê derxe*, wî di peldanka ku tu bi nav dikî de vedike. Di hundirê
arşîvekê de, *Derxe bo* hilbijartinê derdixe.

- *Bi rêçan derxe* peldankên arşîvê çêdike. Bê wê her pel rasterast dikeve peldanka armancê.
- *Tenê ceribîne* arşîvê ji bo çewtiyan kontrol dike û tiştek nanivîse.

*Dar* peldanka armancê ji darekê hildibijêre.
