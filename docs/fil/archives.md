# Mga archive

Ipinapakita ng Navigator ang archive bilang direktoryo: ang `Enter` sa zip o tar file ay papasok dito, at ang mga
file sa loob ay maaaring tingnan at kopyahin palabas gaya ng iba. Tungkol ito sa pagbubukas, paggawa at pag-unpack
ng mga archive.

## Magbukas ng archive

![Isang zip file na nakabukas sa panel sa detalyadong view: ang mga direktoryo at file nito na may laki, laki kapag naka-pack, ratio at petsa, at ang laki kapag naka-pack at ratio ng file sa ilalim ng cursor](shots/open-archive.svg)

Ang `Enter` o `Ctrl+PgDn` sa archive ay papasok dito; ang `..` sa tuktok nito ay palabas muli. Kilala ng `Enter` ang
archive sa pangalan nito: `.zip`, `.tar.gz`, `.7z`, `.deb` at iba pa. Binubuksan ng *File > Archive > Buksan ang
archive*, o ng `Ctrl+PgDn`, ang file sa ilalim ng cursor bilang archive anuman ang pangalan nito, na siyang paraan
para sumilip sa static library (`.a`), o sa AppImage, na patatakbuhin ng `Enter`. Kapag walang tsek ang *Binubuksan
ng ENTER ang archive* sa pahina ng [File panel](settings.md#file-panel) ng mga setting, `Ctrl+PgDn` lamang ang
gumagawa nito.

Sa loob, kinokopya ng `F5` ang mga file palabas. Kung kaya ng format na baguhin, binubura ng `F8` ang mga file at
maaari ring kopyahin ang mga file papasok. Ipinapakita ng detalyadong view ang laki ng bawat file kapag naka-pack
at kung gaano ito na-pack.

| Format | Ang kailangan | Maaaring baguhin |
|---|---|---|
| ZIP, TAR, at TAR na naka-pack gamit ang gzip, bzip2 o xz | Wala | Oo |
| Isang file na naka-pack gamit ang gzip, bzip2, xz o lzma | Wala | Ang file lamang na iyon |
| TAR o isang file na naka-pack gamit ang zstd | Ang programang `zstd`, bago ang Python 3.14 | Oo; para sa isang file, ang file lamang na iyon |
| 7Z | 7-Zip (`7z`, `7zz` o `7za`) | Oo |
| RAR | `unrar`, o ang `7z` o `7zz` ng 7-Zip | Sa `rar` lamang ng RARLAB |
| Mga package ng Debian at RPM, CPIO, mga static library (`.a`) | Wala | Hindi |
| Mga SquashFS image at AppImage | `unsquashfs`, mula sa squashfs-tools | Hindi |

Kapag may nawawalang programa, sinasabi ng `Enter` kung alin ang i-install sa halip na patakbuhin ang file. Ang
archive na may password ay humihingi nito.

## Subukan ang archive

Binabasa ng *File > Archive > Subukan ang archive*, sa loob ng archive, ang mga napiling file at sinusuri ang
bawat isa, o ang buong archive kapag nasa `..` ang cursor at walang minarkahan. Pinangangalanan ang file na bumagsak
sa pagsusuri. Ganito rin ang ginagawa ng *Subukan lamang* sa box na [Extract](#i-extract-ang-mga-file) mula sa labas.

## Gumawa ng archive

Ang `Shift+F1`, o *File > Archive > Gumawa ng archive*, ay nagpa-pack ng pagpili sa bagong archive.

![Ang Create archive box: ang pangalan ng archive, ang uri nito, ang compression at tatlong opsyon](shots/create-archive.svg)

- Ang *I-archive sa* ay ang pangalan ng archive. Bumubukas ang linya sa direktoryo ng kabilang panel; ang pangalang
  walang direktoryo ay gagawa ng archive sa kasalukuyan. Pinipili ng *Puno* ang direktoryo mula sa isang puno. Kung
  nandoon na ang archive, tatanungin ka kung idadagdag dito o papalitan ito.
- Pinipili ng *Uri ng archive* ang format. Sumusunod sa uri ang hulapi ng pangalan, at ang pag-type ng hulapi ay
  pumipili ng uri. Kulay-abo ang uring nangangailangan ng programang hindi mo naka-install, at sinasabi ng linya
  sa itaas ng mga button kung alin.
- Ipinagpapalit ng *Compression* ang oras sa laki, mula *Wala* hanggang *Ultra*. Kulay-abo ang mga antas na wala sa
  format; walang ganito ang payak na TAR.
- Ine-encrypt ng *Password* ang archive. Magagamit ito para sa ZIP at 7Z kapag naka-install ang 7-Zip, at para sa
  RAR. Hihilingin sa iyong i-type ito sa pangalawang pagkakataon.

Mga opsyon:

- Pinananatili ng *Itago ang mga path* ang mga direktoryo ng bawat file sa loob ng archive, hindi ang pangalan
  lamang.
- Binubura ng *Ilipat ang file* ang mga file kapag nasa archive na ang mga ito.
- Pina-pack ng *Sundan ang symlink* ang tinuturo ng link, hindi ang link mismo.

## I-extract ang mga file

![Ang Extract files box: kung saan i-e-extract, naka-tsek ang Extract with path names, Test only, at ang mga button na OK, Cancel, Tree at Help](shots/extract.svg)

Ang `Shift+F2` sa archive, o *File > Archive > I-extract ang archive*, ay nag-a-unpack nito sa direktoryong pangalanan
mo. Sa loob ng archive, ina-unpack ng *I-extract sa* ang pagpili.

- Ginagawa ng *I-extract kasama ang mga path* ang mga direktoryo ng archive. Kapag wala ito, diretso sa direktoryong
  pupuntahan ang bawat file.
- Sinusuri ng *Subukan lamang* ang archive para sa mga error at walang isinusulat.

Pinipili ng *Puno* ang direktoryong pupuntahan mula sa isang puno.
