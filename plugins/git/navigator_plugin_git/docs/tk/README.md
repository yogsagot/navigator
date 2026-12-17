# Git

Git plagini Navigator-a git-i getirýär: panellerde her faýlyň ýagdaýyny we şahany, şeýle hem PyCharm-yň git
gurallaryny -- repozitoriýanyň taryhyny şahalary bilen, üýtgeşmeleri taýýarlamak we commit etmek üçin penjiräni we şahalar
penjiresini. Ol işjeň paneliň ýerleşýän repozitoriýasy bilen işleýär we `git` buýrugyny özi işledýär, şonuň üçin oňa
diňe gurnalan git gerek.

| Buýruk | Düwme | Näme açýar |
|---|---|---|
| `Gurallar > Plaginler > Git > Žurnal` | `Ctrl+Shift+G` | [Žurnal](#žurnal) |
| `Gurallar > Plaginler > Git > Commit...` | `Alt+Shift+G` | [Commit penjiresi](#commit-penjiresi) |
| `Gurallar > Plaginler > Git > Şahalar...` | `Ctrl+Shift+B` | [Şahalar](#şahalar) |

Başga bir plaginiň ýa-da öz düwme baglamalaryňyzyň eýýäm ulanýan düwmesi boş goýulýar; `Parametrler > Konfigurasiýa >
Düwme baglamalary` penjireleriň düwmelerini *Git žurnaly* we *Git commit* bölümlerinde görkezýär. Repozitoriýanyň
daşynda buýruklar çal bolýar we menýu sebäbini aýdýar. Paneldäki faýlyň sag düwme menýusynda (*Plaginler* içinde)
*Git: bu faýlyň taryhy* bar, ol diňe şol faýlyň Žurnalyny açýar.

## Žurnal

Şahalar çep tarapda: *Ähli şahalar*, häzirki (*HEAD*), ýerli şahalar, uzakdakylar (uzakdaky repozitoriýa boýunça) we
tegler. Şahanyň üstünde `Enter` onuň taryhyny görkezýär.

Commit-ler sag tarapda, iň täzesi birinji, her birinde commit grafigi, ondaky şahalar we tegler, temasy, awtory, senesi
we gysga heşi. Ýazylan tekst olaryň üstündäki *Süzgüç* setirine gidýär; ol temasynda, awtorynda ýa-da heşinde ýazylan
her bir söz bar bolan commit-leri galdyrýar. Žurnal `Parametrler > Sazlamalar > Git` näçe diýse, şonça commit okaýar
(başda 1000).

Commit-leriň aşagynda kursordaky commit (heşi, awtory, senesi we doly habary) we onuň üýtgeden faýllary bar. Faýlyň
üstünde `Enter` ýa-da `F3` ony commit-den öňki wersiýasy bilen ýanaşyk görkezýär.

| Düwme | Näme edýär |
|---|---|
| `Tab`, `Shift+Tab` | Şahalaryň, commit-leriň we faýllaryň arasynda geçmek |
| `Enter` | Şahada -- onuň taryhyny görkezmek; commit-de -- onuň faýllaryna geçmek; faýlda -- onuň üýtgeşmelerini görkezmek |
| `F3` | Kursordaky faýl commit-den öňki wersiýasynyň ýanynda |
| `Ctrl+A` | Ähli şahalaryň taryhy |
| `Ctrl+R` | Repozitoriýany täzeden okamak |
| `Esc` | Penjiräni ýapmak |

## Commit penjiresi

Iş agajyndaky üýtgeşmeler *Gapma-garşylyklar*, *Taýýarlanan*, *Üýtgeşmeler* we *Yzarlanmaýan* toparlarynda, her faýl
panelleriň oňa berýän harpy bilen: `M` üýtgedilen, `A` goşulan, `D` pozulan, `R` ady çalşylan, `?` yzarlanmaýan, `U`
gapma-garşylykda. Hem taýýarlananda, hem ondan soň üýtgedilen faýl iki gezek görkezilýär.

| Düwme | Näme edýär |
|---|---|
| `Space`, `Ins` | Kursordaky faýly taýýarlamak, eger taýýarlanan bolsa yza almak; toparyň sözbaşysynda -- tutuş topary. Gapma-garşylykdaky faýly taýýarlamak ony çözülen diýip belleýär |
| `Gray +`, `Gray -` | Ähli üýtgeşmeleri taýýarlamak, ählisini taýýarlanandan çykarmak |
| `Enter`, `F3` | Faýl onuň beýleki wersiýasynyň ýanynda: taýýarlanan faýl HEAD-däkiniň ýanynda, beýlekiler taýýarlananyň ýanynda |
| `F4` | Faýly redaktirlemek |
| `Ctrl+Enter` | Commit etmek |
| `Ctrl+R` | Iş agajyny täzeden okamak |

Habary *Habar* setirine ýazyň ýa-da ony doly Navigator-yň redaktorynda *Habar* arkaly ýazyň: ony şol ýerde ýazdyryň,
we penjire ony yzyna alýar. Täze commit döretmegiň ýerine soňky commit-i üýtgetmek üçin *Düzetmek* belgisini goýuň; şonda
boş habar soňky commit-iň habary bilen doldurylýar. Bir zat taýýarlanýança we habar bolýança *Commit* çal bolýar.
*Yza almak* soranyndan soň kursordaky faýlyň (ýa-da sözbaşynyň üstünde bolsa tutuş toparyň) üýtgeşmelerini yzyna alýar; git
yzarlamaýan faýllara degilmeýär.

Navigator faýly ýazdyranda ýa-da göçürmegi, süýşürmegi ýa-da pozmagy tamamlanda penjire iş agajyny her gezek täzeden
okaýar.

Başga plaginler penjiräniň *Git* menýusyna habar ýazmagyň ýollaryny goşup bilýär: kömekçi plaginiň
*Habary teklip etmek (Kömekçi)* buýrugy taýýarlanandan ugur alyp habar ýazýar.

## Şahalar

Şahalaryň penjiresi: onuň sözbaşysy häzirki şaha, soňra *Täze şaha*, *Tege ýa-da rewiziýa geçmek*, ýerli şahalar we
uzakdakylar. Şaha saýlananda, onuň bilen näme edip bolýandygy açylýar:

- *Geçmek* oňa geçýär. Uzakdaky şaha ony yzarlaýan täze ýerli şaha hökmünde alynýar.
- *Täze şaha şundan* şol ýerden başlanýan şaha döredýär we oňa geçýär.
- *Häzirkä birleşdirmek* ony häzirki şaha birleşdirýär. Birleşdirme gapma-garşylyklarda saklansa, penjire muny aýdýar:
  olary çözüň, faýllary Commit penjiresinde taýýarlaň we commit ediň.
- *At çalyşmak* ýerli şahanyň adyny çalyşýar.
- *Pozmak* soranyndan soň ýerli şahany pozýar. Commit-leri başga hiç bir şahada bolmadyk şaha diňe ikinji soragdan soň
  pozulýar.

Git ret edende (mysal üçin, iş agajynda geçişiň üstünden ýazjak üýtgeşmeleri bar bolsa), onuň öz habary görkezilýär.
Her üýtgeşmeden soň paneller we plaginiň açyk penjireleri repozitoriýany täzeden okaýar.

## Panellerde ýagdaý

Git iş agajynda paneliň sanawyndaky her faýl we katalog harp bilen gutarýar, `Parametrler > Reňkler` içindäki *VCS*
ýazgylarynyň reňklerinde:

| Harp | Manysy |
|---|---|
| `M` | Üýtgedilen |
| `A` | Goşulan (taýýarlanan) |
| `D` | Pozulan |
| `R` | Ady çalşylan ýa-da göçürilen |
| `?` | Yzarlanmaýan |
| `!` | Äsgerilmeýän |
| `U` | Birleşdirilmedik: çözülmeli gapma-garşylyk |

Katalog öz içinde üýtgän zatlaryň iň güýçli harpyny alýar (`U`, soňra `M`, `D`, `R`, `A`, `?`); äsgerilmeýän faýl öz
katalogy barada hiç zat aýtmaýar. Paneliň sözbaşysy şahany atlandyrýar, onuň ýokarky şahasyndan näçe öňdedigini we
yzdadygyny hem görkezip (`main ↑2↓1`; aýrylan HEAD öz commit-ini görkezýär), sözbaşynyň gyssagly maslahaty hem
şony sözler bilen aýdýar. Ýol okap bolmajak derejede gysgalmazdan öň şaha ýer boşadýar.

Git her sanawdan soň plaginiň öz akymynda okalýar, şonuň üçin haýal `git status` paneli hiç haçan saklamaýar.
*Panelleri awtomatik täzelemek* açyk bolsa (`Parametrler > Faýl dolandyryjysy > Sazlamak`), Navigator-yň daşynda
edilen `git add` ýa-da `git commit` derrew görünýär. Diňe ýerli disk okalýar, arhiw ýa-da *Gözleg:* sanawy hiç haçan
okalmaýar.

## Sazlamalar

`Parametrler > Sazlamalar > Git`:

| Sazlama | Näme edýär |
|---|---|
| *Bir gezekde okalýan commit-ler* | Žurnalyň näçe commit okaýandygy |
| *Commit grafigini çekmek* | Temalaryň ýanyndaky grafik |
| *Žurnaly ähli şahalarda açmak* | Žurnal ähli şahalaryň taryhyndan başlaýar, ýogsa häzirki şahadan |
| *Git ýagdaýy* | Panellerde her faýlyň harpy we şaha ([Panellerde ýagdaý](#panellerde-ýagdaý)) |
