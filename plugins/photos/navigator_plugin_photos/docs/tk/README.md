# Suratlar

Suratlar plagini suratyň EXIF maglumatynda näme ýazylandygyny panellerde görkezýär, suratlara olaryň düşürilen wagty
boýunça at berýär we köp suraty birbada özgerdýär. Oňa Pillow, Python-yň surat kitaphanasy gerek (`pip install Pillow`);
ol bolmasa buýruklar çal reňkde bolýar we muny aýdýar.

## Panellerde

*Sütünleri sazlamak* penjiresinde (`Alt+K`) jikme-jik görnüş üçin üç sütün bar, başda hemmesi öçürilen:

| Sütün | Näme görkezýär |
|---|---|
| *Düşürilen* | Suratyň haçan düşürilendigi, kameranyň ýazyşy ýaly |
| *Kamera* | Kameranyň öndürijisi we modeli |
| *Pikseller* | Onuň ini we beýikligi, görnüşi ýaly (kameranyň öwrülen diýip ýazan suraty öwrülen görkezilýär) |

`Alt+B` (tertip) *düşürilen senesi boýunça* tertibini berýär: iň köne suratdan başlap, soňra haçan düşürilendigini
aýtmaýan faýllar.

Suratlar diňe şu sütünleriň biri görkezilende ýa-da panel düşürilen senesi boýunça tertiplenende okalýar, şonuň
üçin olary ulanmaýan bukjaňyzda plagin hiç zat sarp etmeýär. JPEG, TIFF, PNG, WebP we (Pillow-yň olar üçin
plaginleri bilen) HEIC we AVIF suratlary okalýar.

## Düşürilen senesi boýunça at bermek

Suratlary belläň we `Gurallar > Plaginler > Suratlar (EXIF) > Düşürilen senesi boýunça at bermek...` saýlaň ýa-da
suratyň sag düwme menýusyndaky şol bir ýazgyny (*Plaginler* bölüminde). Ol köp faýlyň adyny üýtgetmek gutusyny
(`Alt+A`) açýar, her suratyň düşürilen senesi onuň wagty bolýar, at maskasy bolsa `[Y]-[M]-[D]_[h][m][s]` bolýar:
`IMG_4021.jpg` faýly `2026-07-14_183302.jpg` bolýar. Gutunyň edýän hemme zady bar: maskany üýtgediň
(`[Y][M][D]_[C:3]`, `[N]_[Y]`...), hiç zadyň ady üýtgemezinden öň her täze ady görüň we at üýtgetmegi `Ctrl+Z` bilen
yzyna alyň. Haçan düşürilendigini aýtmaýan surat öz faýlynyň wagtyny ulanýar.

Bu ýerde başlan maskaňyz gutunyň öz maskasy hökmünde saklanmaýar: indiki `Alt+A` siziň şol ýerde iň soňky ulanan
maskaňyzdan başlaýar.

## Suratlary özgertmek

Suratlary belläň we `Gurallar > Plaginler > Suratlar (EXIF) > Suratlary özgertmek...` saýlaň:

| Saýlaw | Näme edýär |
|---|---|
| *Dik öwürmek* | Her suraty kameranyň ýazyşy ýaly, ol nähili tutulan bolsa şeýle öwürýär, şonuň üçin ol hemme ýerde dogry ugurda görünýär |
| *Kiçeltmek* | Iň uzyn tarapy berlen pikseller sanyndan uly suraty kiçeldýär; has kiçisi bolşy ýaly galýar |
| *Metamaglumaty aýyrmak* | EXIF-i (kamera, sazlamalar, düşürilen ýeri) we reňk profilini taşlaýar. Muny suratlary paýlaşmazdan öň ediň |
| *Faýl wagtlaryny saklamak* | Täze faýllar asyl faýllaryň üýtgedilen wagtlaryny saklaýar |
| *Faýl formaty* | JPEG, PNG, WebP ýa-da TIFF hökmünde, ýa-da her birini öz formatynda saklaýar |
| *Hili* | JPEG we WebP üçin: 95 asyldan zordan tapawutlanýar, has pesi has kiçi |
| *Ýazmak* | Asyl faýllaryň üstüne ýa-da adyna goşulma goşulan täze faýllar hökmünde (`photo_edited.jpg`) |

JPEG-i täzeden saklamak, näme saýlanan hem bolsa, her gezek birneme hil ýitirýär. Başga formata öwürmek täze faýl
(`photo.png`) ýazýar we asyl faýly galdyrýar. Her surat ýa doly ýazylýar, ýa-da asla ýazylmaýar: başartmadyk surat
ahyrynda sanalýar, beýlekiler bolsa ýerine ýetirilýär.
