# Mga lugar maliban sa disk

Ang panel ay maaaring magpakita ng higit pa sa mga direktoryo ng iyong disk. Saanman ito naroroon, ang mga file ay tinitingnan, ine-edit, kinokopya at binubura sa parehong paraan.

## Mga archive

Ang `Enter` sa isang archive, tulad ng zip o tar file, ay pumapasok sa loob nito na parang direktoryo. Kopyahin ang mga file palabas dito, o papasok dito, gamit ang `F5`. Saklaw ng [Mga archive](archives.md) ang paggawa at pag-extract.

## Mga server, container at device

Binubuksan ng *Mga Utility > Link* ang panel sa ibang makina o serbisyo. Pinapanatili ng bawat entry ang listahan ng mga koneksyong ginawa mo, para muling kumonekta; inilalarawan ng [Mga koneksyon](connections.md) ang box nito.

| Entry | Ano ang naaabot nito |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Isang server sa pamamagitan ng SSH |
| *FTP* | Isang FTP o FTPS server |
| *SMB* | Isang Windows share |
| *S3* | Isang bucket sa S3 o katugmang serbisyo |
| *Docker container*, *Podman container* | Ang mga file sa loob ng tumatakbong container |
| *Android device* | Isang telepono o tablet, sa pamamagitan ng `adb` |
| *rclone remote* | Anumang remote na naitakda sa `rclone`, tulad ng Google Drive o Dropbox |
| *GVfs/KIO link* | Anumang naaabot ng desktop, tulad ng telepono sa MTP o WebDAV server |

Naka-grey ang isang entry kapag hindi naka-install ang program na kailangan nito; pinangangalanan ng tooltip nito ang program.

Maaari ka ring mag-type ng address kung saan hinihingi ang direktoryo, tulad ng `sftp://user@host/dir` o `smb://host/share`.

Binubuksan ng *Mga Utility > Remote shell* ang shell sa server, sa container o sa device. Isinasara ng *Mga Utility > Diskonekta*, `Alt+H`, ang isang koneksyon; ang panel na nagpapakita nito ay bumabalik sa disk.

## Mga volume

Inililista ng *Disk > Mga volume* ang mga disk at removable media, at nagma-mount, nag-a-unmount at nag-e-eject ng mga ito.

![Ang window na Volumes: tatlong volume kasama ang uri, kung gaano kapuno, at ang bakanteng espasyo at laki](shots/volumes.svg)

### Mga disk image

Ang `Enter` sa isang disk image, isang `.iso` o `.img` file, o *Disk > I-mount ang image* na nasa file ang cursor, ay nagma-mount nito bilang read-only at binubuksan ito sa panel. Ang *Disk > I-unmount ang image*, sa loob ng image o sa mismong image, ay nag-a-unmount muli nito at ibinabalik sa image file ang mga panel na nasa loob nito. Kailangan nito ang udisks2, na pinapatakbo ng karamihan ng mga desktop; pinapatay ng *Nagma-mount ng image ang ENTER* sa pahinang [File panel](settings.md#file-panel) ng mga setting ang bahagi ng `Enter`.

## Ang Basurahan

![Ang Basurahan sa isang panel: isang direktoryo at apat na file na binura, at kung saan galing ang nasa ilalim ng cursor at kailan ito binura](shots/trash.svg)

Inililipat ng `F8` ang mga file sa disk sa Basurahan sa halip na burahin ang mga ito kapag may tsek ang *Inililipat ng F8 sa Basurahan* sa pahinang [File panel](settings.md#file-panel) ng mga setting. Ang box na [Burahin](file-operations.md#burahin) ay may tsek na ang *Ilipat sa Basurahan*; alisin ang tsek para burahin nang tuluyan ang mga file. Ibinabalik ng [Undo](file-operations.md#undo), `Ctrl+Z`, ang huling paglipat sa Basurahan.

Ipinapakita ng *Disk > Basura*, o ng double click sa trash can, ang mga file sa Basurahan sa aktibong panel. Sinasabi ng linya sa ilalim ng panel kung saan galing ang file na nasa ilalim ng cursor at kailan ito binura.

- Ibinabalik ng *File > Ibalik mula sa Basurahan* ang mga napiling file sa pinanggalingan nila.
- Binubura ng `F8` doon ang mga ito nang tuluyan.
- Kinokopya ng `F5` ang mga ito palabas, tulad mula sa anumang direktoryo.

Binubura ng *Disk > Tanggalin ang laman ng Basurahan* ang lahat sa Basurahan nang tuluyan, pagkatapos magtanong.

## Mga bookmark

Nagbubukas ang `Alt+F1` at `Alt+F2` ng listahan ng mga naka-bookmark na direktoryo para sa kaliwa at kanang panel, at ang `Alt+C` para sa aktibo. Nasa [Mga bookmark](bookmarks.md) ang mga key ng listahan.
