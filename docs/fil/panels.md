# Mga panel

Ang file manager ay nagpapakita ng dalawang panel nang magkatabi, at bawat isa ay naglilista ng mga file ng isang direktoryo. Isa sa mga ito ang aktibo: nasa kanya ang cursor bar, at ang mga utos ay gumagana sa kanyang mga file at kadalasang iniaalok ang direktoryo ng isa pang panel bilang paglalagyan ng resulta.

![Isang panel: mauuna ang mga direktoryo, kasunod ang mga file kasama ang kanilang laki, at tatlong linya tungkol sa file na nasa ilalim ng cursor](shots/panel.svg)

## Paglibot

| Key | Ano ang ginagawa nito |
|---|---|
| `Tab` | Lumipat sa isa pang panel |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Ilipat ang cursor |
| `Enter` | Pumasok sa direktoryo o archive, magpatakbo ng program, o magbukas ng file |
| `Backspace`, `Ctrl+PgUp` | Pumunta sa direktoryong magulang |
| `Ctrl+\` | Pumunta sa root directory |
| `Ctrl+R` | Basahin muli ang direktoryo |
| `Alt+Backspace` | Ilista ang mga direktoryong napuntahan mo na |
| `Alt+=` | Ipakita ang parehong direktoryo sa isa pang panel |
| `Ctrl+U` | Palitan ang posisyon ng dalawang panel |

Ang pag-type ng mga letra ay isinusulat sa command line sa ilalim ng mga panel; tingnan ang [command line](console.md).

Kusang binabasa muli ng panel ang direktoryo nito kapag may nagbago roon.

## Mga view

Ang `Ctrl+Y` ay umiikot sa tatlong view ng panel:

![Isang panel sa detalyadong view: ang pangalan, laki, mga attribute at petsa ng bawat file sa mga column](shots/panel-detailed.svg)

- *Simple*: mga pangalan at laki.
- *Detalyado*: mga pangalan kasama ang laki, mga attribute, may-ari at petsa sa mga column. Pinipili ng `Alt+K` ang mga column.
- *Listahan*: mga pangalan lamang, sa ilang column.

Sa simple at detalyadong view, ini-scroll ng `Left` at `Right` ang mahahabang pangalan. Sa detalyadong view, ang pag-click sa pamagat ng column ay nagsusunud-sunod ayon sa column na iyon, at ang pangalawang click ay bumabaligtad ng ayos.

Ipinapakita o itinatago ng `Ctrl+H` ang mga nakatagong file, at ipinapakita o itinatago ng `Alt+I` ang mga linya sa ilalim ng listahan.

## Pagsusunud-sunod

Pinipili ng `Alt+B` ang ayos ng panel: ayon sa pangalan, extension, laki, oras, mga attribute, may-ari o uri, bawat isa sa alinmang direksyon, o walang pagkakasunud-sunod. Nauuna sa listahan ang mga direktoryo bago ang mga file.

## Pagmamarka ng mga file

Gumagana ang mga utos sa mga markadong file, o sa file na nasa ilalim ng cursor kapag walang markado.

| Key | Ano ang ginagawa nito |
|---|---|
| `Ins`, o `Space` kapag walang laman ang command line | Markahan o alisin ang marka ng file at bumaba |
| `Gray +` | Markahan ang mga file na tumutugma sa isang mask |
| `Gray -` | Alisin ang marka ng mga file na tumutugma sa isang mask |
| `Gray *` | Baligtarin ang mga marka |
| `Ctrl+A` | Markahan ang lahat |

Gamit ang mouse, minamarkahan ng gitnang button ang isang file, at ang pag-drag gamit ito ay minamarkahan ang bawat file na madaanan. Ang `Shift` o `Ctrl` na may kasamang left click ay nagmamarka mula sa cursor hanggang sa file na na-click.

Sinasabi ng mga linya sa ilalim ng listahan kung ilang file ang markado at ang kabuuan ng laki nila.

## Mabilis na paghahanap

Sinisimulan ng `Ctrl+S` ang paghahanap ayon sa pangalan: i-type ang mga unang letra at pupunta ang cursor sa unang pangalang nagsisimula sa mga iyon. Ang `Ctrl+S` muli ay pupunta sa susunod. Tinatapos ng `Esc` ang paghahanap; anumang ibang key ay tinatapos ito at ginagawa ang karaniwan nitong ginagawa, kaya ang `Enter` ay direktang papasok sa direktoryong natagpuan.

## Pagkopya gamit ang clipboard

Kinokopya ng `Ctrl+C` ang pagpili at pinuputol ito ng `Ctrl+X`; ang `Ctrl+V` sa ibang direktoryo ay idinidikit ang mga file doon, at nagtatanong tulad ng [Kopya at paglipat](file-operations.md#kopya-at-paglipat). Kinakalimutan ng `Esc` ang mga file. Gumagana ang mga key na ito sa panel habang walang laman ang command line.

## Ang kabilang panig

Ang panig na hindi aktibo ay maaaring magpakita ng ibang bagay sa lugar ng panel:

| Key | Ano ang ipinapakita nito |
|---|---|
| `Ctrl+T` | Isang puno ng mga direktoryo |
| `Ctrl+Q` | Isang mabilis na tanaw ng file na nasa ilalim ng cursor |
| `Ctrl+L` | [Impormasyon](#ang-information-panel) tungkol sa direktoryo, sa disk at sa file na nasa ilalim ng cursor |

Ibinabalik ng parehong key ang panel. Itinatago ng `Ctrl+F1` at `Ctrl+F2` ang kaliwa at kanang panig, itinatago ng `Ctrl+P` ang panig na hindi aktibo, at inililipat ng `Alt+Left` at `Alt+Right` ang hati sa pagitan ng mga panig.

Ang `Alt+F12` ay lumilipat sa Miller columns: isang hanay ng makikitid na column, isa para sa bawat direktoryo sa daan, na may preview ng nasa ilalim ng cursor.

![Miller columns: ang direktoryong src, ang direktoryong navkit sa loob nito na may widget.py sa ilalim ng cursor, at ang simula ng teksto ng widget.py](shots/miller.svg)

## Ang information panel

Inilalagay ng `Ctrl+L` ang impormasyon tungkol sa aktibong panel sa lugar ng isa pang panel, at ibinabalik ng `Ctrl+L` muli ang panel. Sinusundan nito ang aktibong panel habang gumagalaw ka:

![Ang information panel: ang direktoryo at ang mga kabuuan nito, ang file sa ilalim ng cursor kasama ang uri, laki, mga oras, mga attribute, may-ari at mga link nito, ang laki, bakanteng espasyo at label ng disk, at ang memory](shots/info-panel.svg)

- ang pangalan ng direktoryo, at kung ilang file ang laman nito at ang laki ng mga ito;
- ang file sa ilalim ng cursor: ang uri, laki, mga oras, mga attribute, may-ari, bilang ng mga link at inode nito. Ang larawan, tunog, video, PDF at program ay may dagdag pa: ang laki nila sa mga pixel, haba, mga stream, mga pahina o ang mga library na kailangan ng program. Ang makukuha ng tunog o video ay nangangailangan ng `ffprobe` ng FFmpeg;
- ang file system na kinaroroonan ng direktoryo: ang laki, bakanteng espasyo, at ang device o label nito. Sa isang server, ang server at kung paano ginawa ang koneksyon; sa isang archive, ang archive;
- ang memory ng computer, ang magagamit pa ng mga program, at ang kinukuha ng Navigator mismo;
- ang information file ng direktoryo, `DirInfo` o `File_ID.DIZ`, kung mayroon.

Kapag mas marami kaysa sa kasya, inililipat ng `Tab` ang keyboard dito para ma-scroll ito gamit ang mga arrow, `PgUp` at `PgDn`; ini-scroll din ito ng mouse wheel. Pinipili ng pahinang [Info panel](settings.md#info-panel) ng mga setting kung aling mga linya ang ipapakita.

## Higit sa isang file manager

Nagbubukas ang `Ctrl+F3` ng isa pang window ng file manager. Tingnan ang [Mga window](windows.md) para sa paglipat-lipat sa mga window.

## Mga mask ng file

Ilang box ang tumatanggap ng mask ng file. Ang mask ay isa o higit pang pattern na pinaghihiwalay ng `;`, kung saan ang `*` ay kumakatawan sa anumang teksto at ang `?` sa anumang isang karakter. Ang pattern na nagsisimula sa `-` ay nag-aalis ng tinutugma nito, at ang huling pattern na tumutugma sa isang pangalan ang nagpapasya: ang `*;-*.bak` ay bawat file maliban sa mga backup.

## Mga opsyon ng panel

Ang `Alt+S`, o *Panel > Ayusin ang Panel*, ay nagtatakda kung paano naglilista ng mga file ang aktibong panel. Ang parehong mga pagpipilian para sa bawat bagong panel ay nasa pahinang *Default ng panel* ng mga [setting](settings.md#default-ng-panel).

- Pinipili ng *Ayos ayon sa* ang pagkakasunud-sunod: ayon sa pangalan, extension, laki, oras, mga attribute, may-ari o uri, o walang pagkakasunud-sunod. Ibinabaligtad ito ng *Baligtad na ayos*.
- Binibilang ng *Laki ng direktoryo* ang laki ng bawat direktoryo at ipinapakita ito.
- Pinipili ng *Kasalukuyang file*, *Mga napiling file*, *Mga kabuuan* at *Bakanteng espasyo* ang mga linyang ipapakita sa ilalim ng listahan.
- Kinukulayan ng *I-highlight ang mga file* ang mga file ayon sa kanilang uri.
- Inililista ng *Mga executable muna* at *Mga archive muna* ang mga file na iyon bago ang iba.
- Nililimitahan ng *Mask ng file* ang panel sa mga file na tumutugma sa isang [mask](#mga-mask-ng-file).

## Filter

Ang `Alt+Del`, o *Panel > Pagpili > Advanced na filter*, ay pumipili kung aling mga file ang ipapakita ng panel ayon sa kanilang mga extension. Inililista ng box ang `*` at isang mask para sa bawat extension na makikita sa direktoryo.

![Ang box na Filter: isang mask para sa bawat extension sa direktoryo, dalawa sa mga ito ang may marka](shots/filter.svg)

- Minamarkahan ng `Space` o `Ins` ang isang mask at lumilipat sa susunod. Minamarkahan ng `+` ang lahat, ng `-` wala, at binabaligtad ng `*` ang mga marka.
- Ginagawa ng *Ipakita* na ipakita ng panel ang mga markadong mask, o ang nasa ilalim ng cursor kapag walang markado.
- Ginagawa ng *Itago* na hindi isama ng panel ang mga ito.
- Isinasara ng *Isara* ang box. Nananatili itong bukas pagkatapos ng *Ipakita* at *Itago*, kaya makakapagpatuloy ka sa pagpili.

Ang pagpili sa `*` ay nagpapakita muli ng lahat.

## Hanapin ang file

Ang `Alt+F7`, o *File > Hanapin*, ay naghahanap ng mga file ayon sa pangalan at sa laman ng mga ito.

![Ang box na Find File: isang mask ng file, ang tekstong hahanapin, mga opsyon at ang saklaw](shots/find-file.svg)

- Ang *Mask ng file* ay kung anong mga pangalan ang hahanapin. Ang payak na salita na walang `*` at walang tuldok ay nakakahanap ng bawat pangalang nagsisimula rito.
- Nililimitahan ng *Hahanapin* ang paghahanap sa mga file na may ganoong teksto. Iwanang walang laman para maghanap sa pangalan lamang.

### Mga opsyon

- Inilalapat din ng *Advanced na paghahanap* ang mga limitasyong itinakda gamit ang button na *Advanced*.
- Pinag-iiba ng *Case sensitive* ang malalaking letra at maliliit sa teksto.
- Naghahanap ang *Recursive* sa mga subdirektoryo rin.
- Nilalaktawan ng *Buong salita* ang tekstong bahagi ng mas mahabang salita.
- Binabasa ng *Regular expression* ang teksto bilang regular expression, na itinutugma sa mga linya.

### Saklaw

- Hinahanap ng *Buong disk* ang buong disk na kinaroroonan ng panel.
- Hinahanap ng *Kasalukuyang direktoryo* ang direktoryo ng panel.
- Hinahanap ng *Lahat ng drive* ang bawat disk.

### Ang mga resulta

Inililista sa panel ang mga natagpuang file, na may pamagat na *Find:* at ang mask. Maaari mong tingnan, i-edit, kopyahin at burahin ang mga ito roon tulad ng anumang ibang file; sinasabi ng linya sa ilalim ng panel kung saang direktoryo nakalagay ang bawat isa. Ang `Enter` sa `..` ay bumabalik sa direktoryong pinaghanapan mo.

### Advanced na paghahanap

Nagtatakda ang button na *Advanced* ng mga limitasyong may bisa habang may tsek ang *Advanced na paghahanap*:

- Nililimitahan ng *Petsa ay pagkatapos ng* at *Petsa ay bago ang* ang mga file ayon sa kung kailan sila binago. Ang mga petsa ay isinusulat bilang taon-buwan-araw, tulad ng `2026-01-31`.
- Nililimitahan ng *Laki ay mas malaki sa* at *Laki ay mas maliit sa* ang mga ito ayon sa laki.
- Nililimitahan ng *Uri* ang mga ito sa mga executable, symbolic link, nakatagong file, read-only na file, o sirang link.

Inaalis ng *I-clear lahat* ang bawat limitasyon.

### Palitan sa mga file

Binubuksan ng `Alt+Shift+F7` ang parehong box na may isa pang linya, *Palitan ng*. Hinahanap nito ang mga file sa parehong paraan at pinapalitan ang teksto sa bawat isa.

## Gumawa ng list file

Ang `Alt+L`, o *Panel > Gumawa ng list file*, ay nagsusulat ng mga pangalan ng mga markadong file sa isang text file.

![Ang box na Make List File: ang pangalan ng listahan, isang aksyon para sa bawat file at dalawang opsyon](shots/make-list.svg)

- Ang *Pangalan* ay ang file na isusulat. Kung nariyan na ito, tatanungin ka kung papalitan o dadagdagan ang dulo nito.
- Ang *Aksyon*, kapag nilagyan, ay ginagawang script ang listahan: isang linya para sa bawat file, na inilalagay ang pangalan ng file sa tekstong ibibigay mo. Ang ilang linya para sa bawat file ay pinaghihiwalay ng `;`.
- Isinusulat ng *I-save ang mga path sa list file* ang buong path ng bawat file, hindi ang pangalan lamang.
- Isinusulat ng *Kusang alamin kung kailangan ang path* ang path para lamang sa file na wala sa sariling direktoryo ng list file.

Sa isang aksyon, ang mga ito ay kumakatawan sa mga bahagi ng pangalan ng bawat file:

| Isinusulat mo | Nagiging |
|---|---|
| `!` | Ang pangalan na walang extension |
| `.!` | Ang extension, kasama ang tuldok nito |
| `!\` | Ang direktoryo ng file, na nagtatapos sa `/` |
| `!/` | Ang direktoryo ng file, na walang huling `/` |
| `!!` | Isang `!` |

Ang aksyong walang alinman sa mga ito ay dinadagdagan ng pangalan ng file sa dulo nito: ang `cp` ay nagiging `cp name`.

## Pumili ng grupo

Minamarkahan ng `Gray +` ang mga file ng panel na tumutugma sa isang [mask ng file](#mga-mask-ng-file), at inaalis ng `Gray -` ang marka ng mga ito. Ang mga ito rin ay *Pumili ng grupo* at *Alisin ang grupo sa pagpili* sa menu na *Panel*.

![Ang box na Select, na may mask ng file at ang opsyong Except mask](shots/select-group.svg)

Binabaligtad ng *Mask ng hindi kasama* ang mask: ang mga file na hindi nito tinutugma ang minamarkahan o inaalisan ng marka.

## Setup ng mga column

Ang `Alt+K`, o *Panel > Ayusin ang mga column*, ay pumipili kung ano ang ipinapakita ng detalyadong view sa tabi ng bawat pangalan: *Laki*, *Mga attribute*, *Mga link*, *May-ari* at *Petsa*.

![Ang box na Columns Setup, na may tsek ang Size at Date](shots/columns-setup.svg)

- Ipinapakita ng *OK* ang mga column na may tsek.
- Ipinapakita ng *Maikli* ang mga pangalan lamang.
- Ipinapakita ng *Buo* ang bawat column maliban sa *Mga link*.

Ang mga column na sinisimulan ng bagong panel ay nasa pahinang [Mga column](settings.md#mga-column) ng mga setting.

## Hanapin ang mga duplicate

Hinahanap ng *Panel > Hanapin ang mga duplicate* sa ilalim ng direktoryo ng panel ang mga file na pareho ang laman at inililista ang mga ito sa panel, tulad ng paghahanap.

![Ang box na Find duplicates: isang mask ng file para sa mga larawan, isang minimum na laki, at may tsek ang Search subdirectories](shots/find-duplicates.svg)

- Pinipili ng *Mask ng file* kung aling mga file ang pagkukumparahin.
- Inaalis ng *Minimum na laki* ang mas maliliit na file.
- Hinahanap ng *Hanapin sa mga subdirektoryo* ang mga direktoryo sa ibaba rin.

Nauuna ang mga grupong pinakamaraming sinasayang na espasyo, at nananatiling magkakasama ang mga file ng isang grupo anuman ang pagkakasunud-sunod ng panel. Walang minamarkahan: markahan ang mga kopyang ayaw mo at burahin ang mga ito gamit ang `F8`. Nilalaktawan ang mga symbolic link, at ang dalawang hard-linked na pangalan ng isang file ay hindi binibilang na duplicate.

## Utos sa panel

Ang `Alt+Y`, o *Panel > Utos sa panel*, ay nagpapatakbo ng shell command sa direktoryo ng panel at inililista bilang listahan ng panel ang mga file na inilalabas nito, isang pangalan ng file bawat linya. Para ito sa mga utos na sumasagot sa "aling mga file?":

![Ang box na Panelize command na may nakasulat na git ls-files --modified](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Ang command line na nagsisimula sa `|` ay ganito rin ang ginagawa nang walang box.

## Kasaysayan ng mga direktoryo

Ang `Alt+BkSp`, o *Panel > Kasaysayan ng mga direktoryo*, ay naglilista ng mga direktoryong napuntahan na ng mga panel, ang pinakahuli ang una. Binubuksan ng *Pumunta* ang nasa ilalim ng cursor sa aktibong panel, at inaalis ito ng *Burahin ang tala* sa listahan.

![Ang box na Directories History: pitong direktoryo, ang huling napuntahan ang una, at ang mga button na Go to, Delete record at Cancel](shots/directory-history.svg)

## Pag-alala sa isang direktoryo

Pinananatili ng *Panel > Tandaan para sa direktoryong ito* ang ayos ng pagkakasunud-sunod, ang view at ang mask ng file na ipinapakita ng panel ngayon, at ginagamit ang mga ito tuwing nasa direktoryong iyon ang isang panel. Ipinapakita ng *Para rin sa mga subdir nito* ang bawat direktoryo sa ibaba sa parehong paraan, maliban kung may sariling tinandaan ang isa.

Ipinapakita ng *Listahan ng tinandaang direktoryo* ang mga tinandaang direktoryo. Pumupunta ang `Enter` sa isa, at kinakalimutan ito ng `Del`.
