# Tegler

Tegler plagini faýllara we bukjalara öz sözleriňizden teg goşmaga ("iş", "hasap-fakturalar", "okamaly") we soňra olary teg boýunça täzeden tapmaga mümkinçilik berýär. Bu tegler KDE-niň Dolphin programmasynyň ulanýan tegleridir: olar her faýl bilen bilelikde onuň `user.xdg.tags` giňeldilen atributynda saklanýar, şonuň üçin Navigator-da goşulan teg Dolphin-de görünýär we tersine, faýl şol bir görnüşli diskde göçürilende ýa-da süýşürilende bolsa tegler onuň bilen bile geçýär.

## Tegleri görmek

- Panellerde tegli adyň yzynda `•` bolýar.
- *Sütünleri sazlamak* penjiresinde (`Alt+K`) jikme-jik görnüş üçin *Tegler* sütüni bar; ol başda öçürilen we her faýlyň teglerini görkezýär.
- `Alt+B` (tertip) *tegler boýunça* tertibini berýär: ilki tegli faýllar, tegleri boýunça toparlanyp, tegsizler iň soňunda.

## Teg goşmak

Faýllary saýlaň (ýa-da kursory birine goýuň) we `Gurallar > Plaginler > Tegler > Teg...` ýa-da paneliň sag düwme menýusynda (*Plaginler* bölüminde) *Tegler...* saýlaň. Penjirede faýllaryň hemmesiniň umumy tegleri otur bilen aýrylyp görkezilýär. Olary üýtgediň we `Enter` basyň:

- goşan tegiňiz saýlanan her faýla goşulýar;
- aýran tegiňiz saýlanan her faýldan aýrylýar;
- her faýlyň beýleki tegleri üýtgewsiz galýar.

Setiri arassalamak umumy tegleri aýyrýar. Tegde otur bolup bilmeýär.

Tegler faýl atributlary ýaly ýazylýar (`Alt+E`), şonuň üçin faýllaryňyzy goraýan plagin muny ret edip biler, rugsadyňyz ýetmeýän ýerde bolsa *Root hökmünde* hödürlenýär. `Faýl > Yzyna al` (`Ctrl+Z`) tegleri öňki ýagdaýyna gaýtarýar.

## Teg boýunça gözlemek

`Gurallar > Plaginler > Tegler > Teg boýunça gözlemek...` teg soraýar we paneliň bukjasynyň içinde şol tegi bolan ähli faýllary we bukjalary harplaryň uly-kiçiligine garamazdan sanawlaýar (`Red` `red`-i tapýar). Sanaw gözleg sanawydyr: faýllar bilen islendik paneldäki ýaly işläň, `..` bolsa sizi yzyna getirýär.

## Tegler nirede işleýär

Diňe şu kompýuteriň diskindäki faýllarda we diňe faýl ulgamy giňeldilen atributlary saklaýan ýerinde. Linux-yň adaty faýl ulgamlary olary saklaýar (ext4, Btrfs, XFS we täze ýadrolarda tmpfs); FAT we exFAT diskleri saklamaýar, käbir tor paýlaşmalary hem saklamaýar. Şeýle ýerdäki faýlyň ýöne tegi bolmaýar. Arhiwlerde we uzakdaky panellerde hem teg ýok.
