# Mga operasyon sa file

Gumagana ang pagkopya, paglipat, pag-link, paghahati at pag-encode sa pagpili: ang mga markadong file ng aktibong
panel, o ang file sa ilalim ng cursor kapag walang minarkahan. Karamihan sa mga ito ay bumubukas na ang direktoryo
ng kabilang panel ang nakatakdang paglalagyan ng resulta.

## Kopya at paglipat

Kinokopya ng `F5` ang pagpili at pinapalitan ng pangalan o inililipat ito ng `F6`. Iisang box ang binubuksan ng
dalawa: isang linyang nagsasabi kung saan ilalagay, ang mga mode ng pagkopya, at apat na opsyon.

![Ang Copy box: kung saan kokopyahin, ang gagawin sa mga file na nandoon na, at apat na opsyon](shots/copy.svg)

### Saan ilalagay

Ang itatype mo sa linya ang magpapasya sa mangyayari:

| Itinype mo | Ang ibig sabihin |
|---|---|
| Direktoryong umiiral, o pangalang nagtatapos sa `/` | Ang mga file ay mapupunta sa direktoryong iyon |
| Pangalang may `*` o `?` | Pinapalitan ng pangalan ang bawat file ayon sa mask na iyon, sa pupuntahan nito |
| Alinmang ibang pangalan, kapag isang file ang napili | Ang bagong pangalan ng file |
| Alinmang ibang pangalan, kapag maraming file ang napili | Isang direktoryong gagawin at pagkokopyahan |

Inilalapat ang mask sa pangalan at sa extension nang magkahiwalay: ang `*.bak` ay nagbibigay sa bawat file ng
extension na `bak`. Ang mask na walang tuldok ay sumasaklaw sa buong pangalan, kaya pinananatili ng `*` ang bawat
pangalan kung ano ito.

Pinipili ng `F10`, o ng button na *Puno*, ang direktoryo mula sa isang puno. Binubuksan ng `Down` sa linya ang
kasaysayan ng mga lugar na dati mong pinagkopyahan.

### Ang gagawin sa mga file na nandoon na

| Mode | Ang ginagawa nito |
|---|---|
| *Patungan lahat ng umiiral na file* | Pinapalitan ang mga ito nang hindi nagtatanong |
| *Idugtong sa lahat ng umiiral na file* | Idinudugtong ang bawat file sa dulo ng nandoon na |
| *Magtanong bago patungan* | Nagtatanong para sa bawat isa. Maaaring gawing sagot din ang pinili para sa lahat ng natitira |
| *Laktawan lahat ng umiiral na file* | Hindi ginagalaw ang mga ito at kinokopya ang iba |
| *I-refresh ang lumang file* | Pinapalitan ang file kapag mas bago lamang ang kinokopya |

Kapag nagtanong ito, hinahayaan ka ng *Palitan ang pangalan* na bigyan ng ibang pangalan ang kopya.

### Mga opsyon

- Humihinto ang *Suriin ang bakanteng espasyo* bago kumopya kapag kulang ang espasyo sa pupuntahan.
- Pinananatili ng *Itago ang attribute* ang mga pahintulot, may-ari at oras sa mga kopya. Iniuulat ang hindi
  napanatili; magtatagumpay pa rin ang mismong pagkopya.
- Kinokopya ng *Sundan ang symlink* ang tinuturo ng link, hindi ang link mismo.
- Binubura ng *Alisin orihinal* ang mga orihinal kapag nakopya na ang mga ito, kaya ang kopya ay nagiging paglipat.

Natatandaan ang mode at ang mga opsyon hanggang sa umalis ka sa Navigator.

### Habang tumatakbo

Ipinapakita ng progress box ang bilis at ang natitirang oras. Ipinapadala ng *Likuran* ang kopya sa likod para
makapagtrabaho ka pa: lumilitaw ang porsyento sa menu bar, at ibinabalik ng pag-click dito ang box. Kung may
tanong ang kopya habang nasa likod, nagpapakita ng `?` ang porsyento at naghihintay sa iyo. Nagtatanong muna ang
*Ihinto* bago talikuran ang kopya.

Nawawalan ng marka ang mga file na nakopya; pinananatili ng mga nilaktawan ang marka nila.

Binabawi ng `Ctrl+Z` ang kopya; tingnan ang [Undo](#undo).

## Gumawa ng direktoryo

Gumagawa ang `F7` ng direktoryo sa aktibong panel. Mag-type ng path gaya ng `a/b/c` para gawin ang bawat direktoryo
sa daan, o ilang pangalang pinaghihiwalay ng `;` para gumawa ng marami.

![Ang Make directory box, na may linya para sa pangalan](shots/make-directory.svg)

## Mabilis na pagpapalit ng pangalan

Ang `Shift+F6`, o *File > Mga tool sa pangalan > Mabilis na pagpapalit ng pangalan*, ay humihingi sa maliit na box
ng bagong pangalan ng file sa ilalim ng cursor. Pinapalitan nito ang pangalan ng isang file kung nasaan ito; para
maglipat ng file, o magpalit ng pangalan ng marami ayon sa mask, gamitin ang `F6`.

## Maramihang pagpapalit ng pangalan

Ang `Alt+A`, o *File > Mga tool sa pangalan > Maramihang pagpapalit ng pangalan*, ay nagpapalit ng pangalan ng mga
markadong file ayon sa iisang pattern. Ipinapakita ng listahan sa ibabang kalahati ang bawat bagong pangalan bago
may gawin, at sinasabi ng linya sa ilalim nito kung ano ang mali kapag hindi magagamit ang isang pangalan: walang
laman na pangalan, pangalang may `/`, dalawang file na binigyan ng iisang pangalan, o pangalang kinuha na.

![Ang Multi-rename box: ang mga mask, hanapin at palitan, mga opsyon, ang pambilang, at ang listahan ng luma at bagong pangalan](shots/multi-rename.svg)

Tatlong hakbang ang paggawa ng bagong pangalan.

**Ang mga mask.** Binubuo ng *Mask ng pangalan* ang pangalan at ng *Mask ng extension* ang extension. Kinukuha ang
teksto kung ano ito, at pinapalitan ang placeholder na nasa square bracket:

| Placeholder | Ang kinakatawan |
|---|---|
| `[N]` | Ang lumang pangalan na walang extension |
| `[N3]` | Ang ikatlong karakter nito |
| `[N2-5]` | Ang ikalawa hanggang ikalimang karakter nito |
| `[N2-]` | Mula sa ikalawa pataas |
| `[N2,4]` | Apat na karakter mula sa ikalawa |
| `[N-3-]` | Ang huling tatlo |
| `[E]` | Ang lumang extension, hinihiwa sa parehong paraan |
| `[P]` | Ang pangalan ng direktoryong kinaroroonan ng file, hinihiwa sa parehong paraan |
| `[C]` | Isang pambilang, mula sa *Pambilang*, *Hakbang* at *Mga digit* |
| `[C10+5:3]` | Pambilang na nagsisimula sa 10, tumataas ng 5 at may tatlong digit: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Ang petsa at oras ng pagbabago ng file |
| `[[]` `[]]` | Isang `[` at isang `]` |

Ang walang laman na mask ng extension ay nag-iiwan ng pangalang walang tuldok.

**Hanapin at palitan.** Gumagana ang *Hanapin* at *Palitan ng* sa buong pangalang nabuo ng mga mask.

- Kinukuha ng *Regular expression* ang hinahanap bilang regular expression; magagamit na ng kapalit ang `\1` para
  sa isang grupo.
- Pinag-iiba ng *Case sensitive* ang malaki at maliit na titik.
- Isang tugma lamang sa bawat pangalan ang pinapalitan ng *Unang tugma lamang*, hindi lahat.

**Laki ng titik.** *Walang pagbabago*, *maliit*, *MALAKI*, *Malaking Unang Titik* o *Una lamang*.

Inaayos ng *Linisin ang mga pangalan* ang mga pangalan bago ang tatlong hakbang: binabasa ang mga byte na hindi
UTF-8 sa *Code page* na pipiliin mo, nagiging `_` ang mga control character, at binibilang ang mga pangalan sa
iisang direktoryo na magkaiba lamang sa laki ng titik.

Hindi ginagalaw ang file na ganoon pa rin ang lalabas na pangalan. Tama ang pagpapalit ng pangalan ng mga
nagpapalitan sa mga file, `a` patungong `b` at `b` patungong `a`.

### Mga pangalang kailangang linisin

Minamarkahan ng *File > Mga tool sa pangalan > Piliin ang maling pangalan* ang bawat file sa panel na babaguhin ng
*Linisin ang mga pangalan*: pangalang hindi valid na UTF-8, isinulat sa decomposed na anyo ng Unicode, may control
character, at mga pangalang magkaiba sa iba lamang sa laki ng titik. Pagkatapos, pinapalitan sila ng pangalan ng
`Alt+A` na may tsek ang *Linisin ang mga pangalan*.

## Burahin

Binubura ng `F8`, o ng `Del` kapag walang laman ang command line, ang pagpili pagkatapos magtanong. Binubura ng
`Shift+F8`, `Shift+Del` o *File > Burahin ang isang file* ang file sa ilalim ng cursor anuman ang minarkahan.

![Ang Delete box na nagtatanong kung buburahin ang isang file, na may opsyong Recursive delete](shots/erase.svg)

- Binubura ng *Recursive na pagbura* ang mga direktoryo kasama ang lahat ng laman nang hindi nagtatanong sa bawat
  isa.
- Ipinapakita ang *Ilipat sa Basurahan* kapag ginagamit ang [Basurahan](drives.md#ang-basurahan). Kapag walang tsek,
  tuluyang binubura ang mga file.

Kapag walang *Recursive na pagbura*, tatanungin ka tungkol sa direktoryong hindi walang laman, at sa mga file na
hindi mo masusulatan; masasagot ang bawat tanong para sa lahat ng natitira. Itinatakda sa pahina ng
[Mga Kumpirmasyon](settings.md#mga-kumpirmasyon) ng mga setting kung aling mga tanong ang itatanong.

Maaaring ipadala sa likuran ang mahabang pagbura, gaya ng kopya.

## Undo

Binabawi ng `Ctrl+Z`, o *File > I-undo ang operasyon sa file*, ang huling operasyon sa file, at ang susunod na
pindot ay ang nauna rito, hanggang limampu. Sinasabi nito ang gagawin at nagtatanong muna.

| Operasyon | Ang ginagawa ng Undo |
|---|---|
| Kopya, `F5` o paste | Inaalis ang ginawa ng kopya, ngunit ang mga file lamang na walang nagbago mula noon: sa Basurahan kung nasa disk, tuluyan kung sa iba |
| Paglipat, `F6` o cut at paste | Ibinabalik ang mga file |
| Pagpapalit ng pangalan, `F6`, `Alt+F6`, `Shift+F6` o `Alt+A` | Ibinabalik ang mga lumang pangalan |
| Pagbura sa [Basurahan](drives.md#ang-basurahan) | Ibinabalik ang mga file mula sa Basurahan |
| Bagong direktoryo ng `F7` | Inaalis ito, kung walang laman pa |

Tuluyan nang nawala ang file na pinalitan ng kopya o paglipat, at sinasabi ng tanong kung ilan ang mga iyon. Hindi
mababawi ang tuluyang pagbura, mga attribute at mga link, gayundin ang kopya o paglipat papasok o palabas ng
archive. Tumatagal ang listahan ng mga operasyon hanggang umalis ang Navigator at pinagsasaluhan ito ng bawat
window ng file manager. Kapag may teksto ang command line, iniiwan ang `Ctrl+Z` sa command line.

## Mga attribute ng file

Binabago ng `Alt+E` ang mga attribute ng pagpili. Ang binago mo lamang ang inilalapat, kaya napapanatili ng mga
file na magkaiba sa ibang aspeto ang pagkakaiba nila. Inilalapat din ng *Recursive* ang pagbabago sa lahat ng nasa
loob ng mga direktoryo.

![Ang File Attributes box sa pahina ng Mode: ang mga permission bit, ang octal mode, ang user, ang grupo at ang petsa](shots/file-attributes.svg)

- Nasa *Mode* ang mga pahintulot: isang grid ng basa, sulat at takbo para sa may-ari, grupo at iba pa, na katumbas
  ng octal na numero, ang may-ari at grupo, at ang petsa at oras. Sa grid, tinsekan ng `R`, `W` at `X` ang buong
  hanay.
- Inililista ng *ACL* ang mga access control entry bukod sa mode, at nagdaragdag, nag-eedit at nag-aalis ng mga
  ito.
- Inililista ng *Mga xattr* ang mga extended attribute.
- Nasa *Mga flag* ang mga flag ng file system, gaya ng immutable at append-only.

Ang box na nagpapakita ng `?` ay nangangahulugang magkaiba ang mga file doon; huwag itong galawin para mapanatili
ang bawat file kung ano ito.

### Mga ACL entry

Binubuksan ng *Idagdag* at *I-edit* sa pahina ng *ACL* ang isang entry. Sinasabi ng *Uri* kung user o grupo ang
pinangalanan, pinipili ng *Pangalan* kung alin, at ang *Pahintulot* ay *Basa*, *Sulat* at *Takbo*. Ginagawa ng
*Default, minamana ng mga bagong file* na default na entry ng direktoryo ang entry: minamana ito ng anumang gagawin
sa loob ng direktoryo.

### Mga extended attribute

Binubuksan ng *Idagdag* at *I-edit* sa pahina ng *Mga xattr* ang isang attribute, ang *Pangalan* at ang *Halaga*
nito. Ang halaga ay teksto, o `0x` na sinusundan ng mga hex digit, o `0s` na sinusundan ng base64. Pinananatiling
teksto ng mga panipi sa paligid ng halaga ang halaga.

## Mga link

Gumagawa ang `Shift+F5` ng mga link sa pagpili sa direktoryong pangalanan mo.

![Ang Create link box: kung saan ilalagay ang link, symbolic o hard, at ang opsyong Relative link](shots/links.svg)

- Gumagawa ang *Symbolic link* ng maliit na file na may path ng orihinal. Maaari itong tumuro sa direktoryo, at sa
  ibang disk.
- Binibigyan ng *Hard link* ang file ng pangalawang pangalan. Gumagana lamang ito sa mga file, at sa iisang file
  system lamang.
- Isinusulat ng *Relative na link* ang path na kaugnay ng link, kaya maaaring ilipat nang magkasama ang link at
  ang orihinal. Para sa mga symbolic link lamang ito.

Mas marami pa sa *File > Mga link*: pag-edit kung saan tumuturo ang link, paggawang relative o absolute ng mga link,
pagmamarka ng mga sirang link, at pagpapakita ng bawat pangalan ng file na may hard link.

### Pagbabago kung saan tumuturo ang mga link

Binabago ng *File > Mga link > I-edit ang target ng link* ang mga napiling symbolic link.

- Kapag isang link ang napili, hawak ng isang linya ang target nito para i-edit mo. Isinusulat ng *Relative na
  link* ang bagong target na kaugnay ng link.
- Kapag marami, binabago ng *Hanapin* at *Palitan ng* ang parehong bahagi ng bawat target, na kailangan kapag
  lumipat ang isang puno.

Isinusulat muli ng *Gawing relative* at *Gawing absolute* ang target ng bawat napiling link sa kabilang paraan,
na umaabot sa parehong file. Minamarkahan ng *Piliin ang sirang link* ang bawat link sa panel na walang tinuturo:
yaong may markang `!` sa listahan kapag walang icon na ipinapakita.

### Bawat pangalan ng file

Ang file na may mga hard link ay may maraming pangalan, marahil sa magkakaibang direktoryo. Hinahanap ng *File >
Mga link > Ipakita ang hard link* ang bawat pangalan ng file sa ilalim ng cursor sa file system nito at inililista
ang mga ito sa panel, gaya ng paglista ng [Find file](panels.md#hanapin-ang-file) sa nahanap nito; ibinabalik ka ng
`Enter` sa `..`. Nilalaktawan ang mga direktoryong hindi mo mababasa, kaya maaaring mas kaunti ang mahanap na
pangalan kaysa sa mayroon ang file. Ipinapakita ng column na *Mga link* sa detalyadong view kung ilang pangalan ang
mayroon ang file.

## Hatiin at pagsamahin

Gumagana ang *File > Hatiin/pagsamahin* sa file sa ilalim ng cursor, at ang pangalan ng file ang nagpapasya kung
alin sa dalawa ang gagawin.

### Paghahati

Ang anumang karaniwang file ay hinahati sa mga bahaging may pangalang `NAME.001`, `NAME.002` at iba pa, sa
direktoryong pangalanan mo.

![Ang Split file box: kung saan ilalagay ang mga bahagi, ang laki ng bahagi, at ang opsyon ng checksum file](shots/split.svg)

- Ang *Laki ng hati* ay ang laki ng bawat bahagi: bilang ng byte, o numerong sinusundan ng `K`, `M` o `G`, gaya ng
  `100M` o `1.44M`.
- Isinusulat din ng *Isulat ang checksum file (.crc)* ang `NAME.crc`, na may pangalan, laki at checksum ng file.
  Dahil dito, masusuri ang pinagsamang file.

Hindi hinahati ang file na hindi lalampas sa isang bahagi. Nakakapagsama ng mga bahaging ito ang Total Commander,
Double Commander at 7-Zip.

### Pagsasama

Sa isang bahagi (`NAME.001`) o sa `NAME.crc` ng isang set, binubuo muli ng utos ang file sa direktoryong
pangalanan mo. Binabasa nito ang mga bahagi nang sunud-sunod hanggang may kulang. Kapag may `.crc` file, sinusuri
rin nito ang resulta; kung hindi tumugma ang checksum, pinananatili ang file at sinasabihan ka.

## UU encode at decode

Ginagawang payak na teksto ng UU encoding ang anumang file para maipadala kung saan teksto lamang ang pinapayagan.

### Pag-encode

Ine-encode ng `Ctrl+F7` ang file sa ilalim ng cursor sa `NAME.uue`. Ang malaking file ay isinusulat sa mga seksyon,
isang file bawat isa.

![Ang UU Encode box: ang file na isusulat, ang mga prefix, ang antas ng checksum, mga linya bawat seksyon at ang mga dulo ng linya](shots/uu-encode.svg)

- Nagdaragdag ang *Mga prefix* ng mga linya bago ang data: ang petsa at oras ng file, ang character table na
  ginamit, at mga estadistika.
- Nagdaragdag ang *Antas ng checksum* ng mga checksum para matagpuan ang pinsala sa pagde-decode: wala, ng buong
  file, ng bawat seksyon, ng bawat linya, o ang 64-bit.
- Ang *Linya bawat seksyon* ay kung ilang linya ng data ang mapupunta sa isang seksyon.
- Pinipili ng *Format ng file* kung paano nagtatapos ang mga linya: gaya sa DOS, o gaya sa UNIX.

### Pagde-decode

Dine-decode ng `Ctrl+F8` ang file sa ilalim ng cursor sa direktoryong pangalanan mo. Maaaring maglaman ang isang file
ng ilang naka-encode na file at ang mga seksyon nila sa anumang pagkakasunud-sunod.

- Nagtatanong ang *Suriin ang umiiral na file* bago palitan ang file na nandoon na.
- Ipinapakita ng *Ipakita ang mga error* ang bawat error na natagpuan sa data.
- Isinusulat ng *I-save ang sirang file* ang file kahit nasira ang data nito.

## Mga checksum

Ang listahan ng checksum ay may digest ng bawat file, para masuri ang mga file sa kalaunan kung may pinsala o
pagbabago.

![Ang Calculate Checksums box: limang algorithm, isang listahan o isang listahan bawat file, at ang pangalan ng listahan](shots/checksums.svg)

Hina-hash ng *File > Encoding > Mga checksum > Kuwentahin* ang mga markadong file, at ang lahat ng nasa loob ng
markadong direktoryo.

- Ang *Algorithm* ay *MD5*, *SHA-1*, *SHA-256*, *SHA-512* o *BLAKE2b*.
- Nagsusulat ang *Isang listahan sa lahat* ng isang listahan, na pinangalanan sa linyang *List file*. Nagsusulat
  ang *Sariling listahan bawat file* ng listahan sa tabi ng bawat file.

Binabasa ng *Suriin* ang mga markadong listahan, o ang listahan sa ilalim ng cursor, hina-hash muli ang mga file
na pinangalanan ng mga ito at iniuulat kung ilan ang tumugma. Ang mga file na hindi tumugma, o nawawala, ay
nakalista sa ilalim ng *Mga problema*.

Ang mga listahan ay yaong isinusulat at sinusuri ng `md5sum`, `sha256sum` at mga kauri nito, kaya maaaring suriin ng
alinmang panig ang sa kabila. Nalalaman ang algorithm ng listahan sa pangalan nito, gaya ng `.sha256sum`,
`.sha256` o `SHA256SUMS`, at kung hindi, sa haba ng mga digest nito.

## Encryption

Ang *File > Encoding > Encryption* ay nag-e-encrypt at nagde-decrypt ng mga file gamit ang GnuPG (`gpg`) o `age`.
Kulay-abo ang programang hindi naka-install.

![Ang Encrypt Files box: ang programa, isang passphrase o mga key ng tatanggap, at dalawang opsyon](shots/encryption.svg)

Gumagana ang *I-encrypt* sa mga markadong file, at sa lahat ng nasa loob ng markadong direktoryo. Isinusulat ang
bawat file sa tabi nito bilang `NAME.gpg` o `NAME.age`.

- Ang *Programa* ay *GnuPG (gpg)* o *age*.
- *I-encrypt sa* isang *Passphrase*, na itinatype nang dalawang beses, o sa *Mga key ng tatanggap*. Pinaghihiwalay
  ng espasyo ang mga tatanggap: key ID o fingerprint para sa gpg, mga key o file ng mga key para sa age. Pumipili
  ang *Mga key...* mula sa mga key ng gpg.
- Isinusulat ng *ASCII armor* ang mga na-encrypt na file bilang teksto; pinapangalanan sila ng gpg na `NAME.asc`.
- Inaalis ng *Burahin ang mga orihinal* ang bawat file kapag naisulat na ang na-encrypt na kopya nito.

Gumagana ang *I-decrypt* sa mga markadong na-encrypt na file, o sa nasa ilalim ng cursor, at isinusulat ang bawat
isa pabalik sa tabi nito sa pangalang walang hulapi. Hinihingi lamang ang passphrase kapag kailangan ito ng file,
at isang beses para sa lahat.

## I-convert ang teksto

Isinusulat muli ng *File > Encoding > I-convert ang teksto* ang mga markadong text file, o ang nasa ilalim ng
cursor, sa ibang encoding o may ibang dulo ng linya. Binabago ang bawat file sa mismong lugar nito.

![Ang Convert Text Files box: ang encoding na isusulat, kung paano babasahin ang ibang file, at ang mga dulo ng linya](shots/convert-text.svg)

- Ang *Encoding* ay ang encoding na pagsusulatan ng mga file.
- Ang *Basahin non-UTF-8 bilang* ay ang encoding na ipinapalagay para sa file na hindi UTF-8 at walang byte order
  mark. Kapag walang napili, hindi ginagalaw ang ganoong file.
- *Mga dulo ng linya*: *Panatilihin bawat isa*, *LF (Unix)*, *CRLF (DOS, Windows)* o *CR (lumang Mac)*.
- Ibinibigay ng *Panatilihin ang oras ng file* sa bawat isinulat muling file ang oras na mayroon ito.

Ang file na mukhang binary, ang file na hindi maisusulat ng napiling encoding ang teksto, at ang napakalaking file
ay hindi ginagalaw, at sinasabi sa iyo kung bakit. Hindi isinusulat ang file na walang magbabago.

## Buksan sa

Binubuksan ng *File > Buksan sa* ang file sa ilalim ng cursor sa isa sa mga application ng desktop, na pinili sa
listahan ng mga humahawak sa uri nito, ang karaniwan ang nauuna.

- Inililista ng *Ibang application* ang bawat iba pang naka-install na application.
- Pinipili ng *Gawing default* ang application na magbubukas sa uri mula ngayon, at walang binubuksan.
- Humihingi ang *Utos...* ng sarili mong command line. Ang `!.!` dito ay kumakatawan sa file; kung wala ito, sa
  dulo ilalagay ang pangalan ng file. Tumatakbo ang utos sa console, at may kasaysayan ng mga ginamit na utos ang
  bawat extension.

Kailangan nito ang `gio` ng desktop o ang mga tool ng KDE; tingnan ang *Desktop integration* sa pahina ng
[Komunikasyon](settings.md#komunikasyon) ng mga setting. Kinukuha muna ang file sa server. Hindi ibinabalik ang
binago ng isang application; ang binago ng isang *Utos...* ay ibinabalik, kapag natapos na ang utos.

Binubuksan din ng `Enter` sa file na walang entry sa `extensions.ini` na kumukuha dito ang application ng desktop,
habang may tsek ang *Ipasa sa desktop ang ibang file* sa pahina ng [File panel](settings.md#file-panel).

## I-print

Ipini-print ng `Ctrl+F9`, o *File > I-print*, ang mga napiling file pagkatapos magtanong. Pumupunta ang mga ito sa
printer ng sistema sa pamamagitan ng `lp`, o `lpr` kung walang `lp`, na nagpi-print sa `$PRINTER` o sa default na
printer. Nilalaktawan ang mga direktoryo, at inaalisan ng marka ang bawat file kapag naipadala na sa printer.
Ipini-print ng editor ang teksto nito gamit ang `F8`.
