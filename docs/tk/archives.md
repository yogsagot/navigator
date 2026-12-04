# Arhiwler

Navigator arhiwi bukja hökmünde görkezýär: zip ýa-da tar faýlynda `Enter` onuň içine girýär, onuň içindäki faýllary beýleki faýllar ýaly görüp we göçürip çykaryp bolýar. Bu sahypa arhiwleri açmak, döretmek we çykarmak barada.

## Arhiwi açmak

![Panelde jikme-jik görnüşde açylan zip faýly: onuň bukjalary we faýllary ölçegi, gysylan ölçegi, gysyş derejesi we senesi bilen, kursordaky faýlyň gysylan ölçegi we derejesi](shots/open-archive.svg)

Arhiwde `Enter` ýa-da `Ctrl+PgDn` onuň içine girýär; onuň ýokarsyndaky `..` yzyna çykarýar. `Enter` arhiwi ady boýunça tanaýar: `.zip`, `.tar.gz`, `.7z`, `.deb` we şuňa meňzeşler. *Faýl > Arhiw > Arhiwi açmak* ýa-da `Ctrl+PgDn` kursordaky faýly ady nähili bolsa-da arhiw hökmünde açýar, statik kitaphananyň (`.a`) ýa-da `Enter` işletjek AppImage-iň içine seretmek şeýle bolýar. Sazlamalaryň [Faýl panelleri](settings.md#faýl-panelleri) sahypasynda *ENTER arhiwi açýar* bellenmedik bolsa, diňe `Ctrl+PgDn` açýar.

Içinde `F5` faýllary çykaryp göçürýär. Format üýtgedilip bilinýän ýerinde `F8` faýllary pozýar we faýllary içine hem göçürip bolýar. Jikme-jik görnüş her faýlyň gysylan ölçegini we näçe gysylandygyny görkezýär.

| Format | Näme gerek | Üýtgedip bolýarmy |
|---|---|---|
| ZIP, TAR we gzip, bzip2 ýa-da xz bilen gysylan TAR | Hiç zat | Hawa |
| gzip, bzip2, xz ýa-da lzma bilen gysylan ýeke faýl | Hiç zat | Diňe şol ýeke faýl |
| zstd bilen gysylan TAR ýa-da ýeke faýl | `zstd` programmasy, Python 3.14-den öň | Hawa; ýeke faýl bolsa, diňe şol faýl |
| 7Z | 7-Zip (`7z`, `7zz` ýa-da `7za`) | Hawa |
| RAR | `unrar`, ýa-da 7-Zip-iň `7z` ýa-da `7zz` | Diňe RARLAB-yň `rar` bilen |
| Debian we RPM paketleri, CPIO, statik kitaphanalar (`.a`) | Hiç zat | Ýok |
| SquashFS şekilleri we AppImage-ler | squashfs-tools-dan `unsquashfs` | Ýok |

Programma ýok bolanda, `Enter` faýly işletmän haýsy programmanyň gurnalmalydygyny aýdýar. Parollanan arhiw parol soraýar.

## Arhiwi barlamak

Arhiwiň içindäki *Faýl > Arhiw > Arhiwi barlamak* saýlanan faýllary, ýa-da kursor `..` üstünde bolup hiç zat bellenmedik bolsa bütin arhiwi okap, her birini barlaýar. Barlagdan geçmedik faýlyň ady aýdylýar. [Çykarmak](#faýllary-çykarmak) gutusyndaky *Diňe barlamak* daşyndan şony edýär.

## Arhiw döretmek

`Shift+F1` ýa-da *Faýl > Arhiw > Arhiw döretmek* saýlaýyşy täze arhiwe gaplaýar.

![Arhiw döretmek gutusy: arhiwiň ady, görnüşi, gysyş we üç parametr](shots/create-archive.svg)

- *Arhiwe* arhiwiň ady. Setir beýleki paneliň bukjasynda açylýar; bukjasyz at arhiwi şu bukjada döredýär. *Agaç* bukjany agaçdan saýlaýar. Arhiw eýýäm bar bolsa, oňa goşmalymy ýa-da çalyşmalymy diýip soralýar.
- *Arhiwiň görnüşi* formaty saýlaýar. Adyň soňy görnüşe eýerýär, soňuny ýazsaňyz görnüşi saýlaýar. Gurnalmadyk programma gerek bolan görnüş çalaryp görkezilýär, düwmeleriň ýokarsyndaky setir haýsydygyny aýdýar.
- *Gysyş* wagty ölçege çalyşýar, *Ýok*-dan *Ultra*-a çenli. Formatda bolmadyk derejeler çalaryp görkezilýär; ýönekeý TAR-da hiç biri ýok.
- *Parol* arhiwi şifrleýär. Ol ZIP we 7Z üçin 7-Zip gurnalan bolsa, we RAR üçin elýeterli. Ony ikinji gezek ýazmagyňyz soralýar.

Parametrler:

- *Ýollary saklamak* her faýlyň diňe adyny däl, onuň bukjalaryny arhiwiň içinde saklaýar.
- *Faýllary süýşürmek* faýllar arhiwe düşenden soň olary pozýar.
- *Baglanyşyga eýer* baglanyşygyň özüni däl, onuň görkezýän zadyny gaplaýar.

## Faýllary çykarmak

![Faýllary çykarmak gutusy: nirä çykarmaly, Ýollary bilen çykarmak bellenen, Diňe barlamak we OK, Bes et, Agaç we Kömek düwmeleri](shots/extract.svg)

Arhiwde `Shift+F2` ýa-da *Faýl > Arhiw > Arhiwi çykarmak* ony ady beren bukjaňyza açýar. Arhiwiň içinde *Çykarmaly ýeri* saýlaýyşy açýar.

- *Ýollary bilen çykarmak* arhiwiň bukjalaryny döredýär. Ol bolmasa her faýl göni maksat bukjasyna gidýär.
- *Diňe barlamak* arhiwde ýalňyşlyk barlaýar we hiç zat ýazmaýar.

*Agaç* maksat bukjasyny agaçdan saýlaýar.
