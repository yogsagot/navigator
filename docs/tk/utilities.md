# Gurallar

## Prosesler sanawy

*Gurallar > Prosesler sanawy* işleýän prosesleri görkezýär.

![Prosesler sanawy penjiresi: sekiz proses, olaryň ulanyjysy, ýagdaýy, CPU paýy, ýady we buýrugy](shots/process-list.svg)

| Düwme | Näme edýär |
|---|---|
| Ýazmak, `F4` | Sanawy buýrugynda, adynda, ulanyjysynda ýa-da belgisinde tekst bar proseslere çenli süzmek; `Esc` ony arassalaýar |
| `Ctrl+T` | Prosesleri ata-eneler we çagalar agajy hökmünde görkezmek |
| `Ctrl+H` | Diňe öz proseslerinizi görkezmek |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Belgi, ulanyjy, ýagdaý, CPU ýüki, ýat, buýruk boýunça tertiplemek |
| `Left`, `Right` | Uzyn buýruklary aýlamak |
| `F3` | Prosesiň jikme-jikliklerini görkezmek |
| `F7` | Saýlan signaly ibermek |
| `F8`, `Del` | Soradyp, prosesi gutarmak |
| `Ctrl+R` | Sanawy täzeden okamak |

Sütüniň sözbaşysyna basmak sanawy şol boýunça tertipleýär. Rugsat ýetmezçiliginden signal ret edilende, ony root hökmünde
iberjekdigiňiz teklip edilýär.

## Hyzmatlar

*Gurallar > Hyzmatlar* ulgamyň hyzmatlaryny sanaýar we olary systemd, OpenRC, runit ýa-da SysVinit arkaly dolandyrýar.

![Hyzmatlar penjiresi: ýedi unit, olaryň ýagdaýy we ulgam açylanda başlaýandygy](shots/services.svg)

| Düwme | Näme edýär |
|---|---|
| `Enter` | Hyzmatyň jikme-jikliklerini görkezmek |
| `F3` | Onuň žurnalyny görkezmek we yzarlamak |
| `F4` | Onuň konfigurasiýasyny düzetmek |
| `F5`, `F6`, `F7` | Başlatmak, täzeden başlatmak, täzeden ýüklemek |
| `F8`, `Del` | Soradyp, duruzmak |
| `Ctrl+E`, `Ctrl+D` | Ulgam açylanda başlamagy açmak we ýapmak |
| `Ctrl+U` | Öz hyzmatlaryňyzy görkezmek |
| `Ctrl+A` | Her görnüşli unit-leri görkezmek |
| `Ctrl+S` | Sanawy süzmek |
| `Ctrl+R` | Sanawy täzeden okamak |

Ulgam hyzmatyny üýtgetmek adatça root talap edýär, ol size teklip edilýär.

## Ulgam monitory

*Gurallar > Ulgam monitory* her prosessoryň ýüküni, ulanylýan ýady we swap-y, şeýle hem maşynyň habar berýän temperaturalaryny we
wentilýator tizliklerini görkezýär.

![Ulgam monitory penjiresi: her prosessor üçin zolak, ýat we swap, we iki temperatura](shots/system-monitor.svg)

## Gurşawy düzetmek

*Gurallar > Gurşawy düzetmek* Navigator-dan başladylan programmalara berilýän gurşaw üýtgeýänlerini görkezýär we olary
üýtgetmäge mümkinçilik berýär.

![Gurşaw üýtgeýänleriniň redaktory: sanawdaky üýtgeýänler we kursoryň astyndakynyň bahasy](shots/environment.svg)

- *Üýtgeýänler* atlary sanaýar. Kursoryň astyndakynyň bahasy *Baha* setirinde, şol ýerde ony düzedip bilersiňiz.
- *At çalyş* üýtgeýäne başga at berýär.
- *Goşmak* täze üýtgeýän goşýar.
- *Pozmak* kursoryň astyndaky üýtgeýäni aýyrýar.
- *OK* üýtgetmeleri saklaýar; *Bes et* hemmesini taşlaýar.

Üýtgetmeler şondan soň Navigator-yň başladýan programmalaryna ýetýär: daşarky görüji we redaktor, ulanyjy menýusynyň
buýruklary we konsoldaky şel. Olar Navigator-dan çykýançaňyz saklanýar.

## Ulgam barada maglumat

*Gurallar > Ulgam barada maglumat* maşynyň näme bolýandygyny görkezýär: *Ene plata* we prosessor, *Diskler*,
*Ýat*, we *Başga* bölüminde ulgam, onuň ýadrosy, hostuň ady we näçe wagt işleýändigi.

![Ulgam barada maglumat dialogy: ene plata, diskler, ýat we ulgam](shots/system-information.svg)

## Senenama

*Gurallar > Senenama* aýy görkezýär, şu gün bellenen. Hepdeleriň aşagynda kursoryň astyndaky gün
[Ýurt](settings.md#ýurt) sazlamalarynyň sene formatynda ýazylýar.

![2026-njy ýylyň ýanwar aýyny görkezýän Senenama penjiresi](shots/calendar.svg)

| Düwme | Näme edýär |
|---|---|
| Peýkamlar | Günden güne geçmek |
| `PgUp`, `PgDn` | Öňki we indiki aý |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Öňki we indiki ýyl |
| `M`, `Y` | Aýy ýa-da ýyly sanawdan saýlamak |
| `T` | Şu güne geçmek; şeýle hem *Şu güne geçmek* düwmesi |
| `C` | Başga senenama bilen Grigorian senenamasynyň arasynda çalyşmak |
| `Esc` | Senenamany ýapmak |

*Senenama* menýusynda şol buýruklar we ýene ikisi bar. *Senenama ulgamy* aýy başga senenamada görkezýär,
meselem ýewreý, yslam ýa-da pars senenamasynda. *Senenama görnüşi* Grigorian aýyň ýanynda ondan näme görkezilýänini aýdýar:
diňe onuň aýy, Grigorian aýyň aşagynda onda ýazylan gün, onuň aýy we aşagynda Grigorian gün ýazylan, ýa-da iki aý
ýanaşyk.

## Nyşanlar tablisasy

`Ctrl+B` ýa-da *Gurallar > Nyşanlar tablisasy* nyşany tapýar we ony kursoryň ýerinde ýazýar.

![Nyşanlar tablisasy dialogy: çepde bloklar, Basic Latin nyşanlary, saýlananyň ady we kodlary](shots/character-table.svg)

- *Gözleg* nyşanlary ady boýunça tapýar, meselem `arrow` ýa-da `euro`.
- Çepdäki sanaw nyşanlar toparyny saýlaýar, onuň aşagyndaky setir toparlary ady boýunça daraldýar.
- Sagdaky tor topary görkezýär. Kursoryň astyndaky nyşan aşakda beýan edilýär.
- *Goýmak* nyşany ýazýar, *Göçürmek* ony buferre goýýar.

Ýönekeý ASCII nyşanlaryna sazlanan terminalda tablisa DOS Navigator-yň *ASCII tablisasy*: 256 nyşan, kursoryň astyndakynyň
kody onluk we hex görnüşinde.

## SmartPad

`Alt+Q` ýa-da `≡` menýusyndaky *SmartPad* sessiýadan sessiýa saklanýan bloknot açýar. Her gezek açylanda ol soňuna sene
we wagt bilen setir goşýar we kursory onuň aşagyna goýýar, şeýdip bloknot žurnal ýaly okalýar. Ol
[redaktor](editor.md) penjiresi we ýapylanda özi saklanýar.

## Ulgam menýusy

Menýu zolagynyň çep ujundaky `≡` menýusynda Navigator-yň bütinine degişli zatlar bar.

| Element | Näme edýär |
|---|---|
| *Programma barada* | Wersiýany, ygtyýarnamany we awtory görkezýär |
| *Buýruklar palitrasy* | Islendik [buýruk](windows.md#buýruklar-palitrasy) birnäçe harpy boýunça tapýar |
| *Ekrany täzelemek* | Ähli ekrany başga programmanyň galdyrany üstünden täzeden çekýär |
| *Ekrana dynç bermek* | Ekran saklaýjyny häzir başladýar |
| *Ekran tutujy*, `Shift+Alt+Ins` | Ekranyň gönüburçlugyny buferre göçürýär |
| *Ulanyjy ekrany*, `Alt+F5` | [Konsoly](console.md#konsol) düwme basylýança görkezýär |
| *Çykyş penjiresi*, `Ctrl+O` | Konsolda ýazmak üçin penjireleri aýryp goýýar we yzyna getirýär |
| *SmartPad*, `Alt+Q` | [Bloknoty](#smartpad) açýar |
| *Sebet açmak/ýapmak* | Pozmak üçin faýllar taşlanýan sebedi görkezýär ýa-da gizleýär |
| *Oýunlar > Tetris we Pentiks*, `Alt+F9` | [Oýny](game.md) açýar |

`Alt+X` Navigator-dan çykýar. Ol ilki soraýar; soragdaky *Gaýtadan soramazlyk* ýa-da
[Tassyklamalar](settings.md#tassyklamalar) sahypasyndaky *Çykmagy tassyklamak* soragy öçürýär.
