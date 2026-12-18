# rclone

Binubuksan ng rclone plugin sa isang panel ang anumang remote na kilala ng `rclone` (Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, isang WebDAV server at mga pitumpu pa): i-browse ang mga ito, tingnan at i-edit ang mga file, at kopyahin ang mga ito papasok at palabas gamit ang `F5`. Kailangan nito ang command na `rclone`; kapag wala ito, naka-grey ang entry nito.

## Pagbubukas ng remote

Ang `Mga Utility > Link > rclone remote...` (o ang *rclone remote* sa ilalim ng *Link* sa kahon ng `Alt+F1`/`Alt+F2`) ay nagbubukas ng link manager gaya ng sa ibang mga protocol (ang pahinang *Mga koneksyon* ng Help). Sa ibaba ng iyong mga naka-save na link, inililista nito ang bawat remote na na-set up ng `rclone config`, kasama ang uri nito; pumili ng isa at pindutin ang *Kumonekta*. Binabasa muli ng `Ctrl+R` ang listahan.

- Ang *Remote* ay ang pangalan ng remote, eksakto kung paano ito pinangalanan ng `rclone config`.
- Ang *Direktoryo* ay kung saan nagsisimula ang panel; kapag walang laman, ang root ng remote.
- Pinapatakbo ng *I-configure...* ang `rclone config` sa isang window, para mag-set up, magbago o mag-alis ng mga remote.

Ang rclone configuration na nakaimbak nang naka-encrypt ay humihingi ng password nito nang isang beses, at maaari itong ingatan sa keyring ng desktop.

Mula sa command line: `nav rclone://REMOTE/dir`.

## Ano ang gumagana

Gumagana ang paglilista, pagtingin, pag-edit, pagkopya papasok at palabas, paggawa ng mga direktoryo, pagpapalit ng pangalan at pagbura gaya ng sa disk, hangga't pinapayagan ng serbisyo: sa remote na hindi makapagpalit ng pangalan ng direktoryo, kinokopya ang direktoryo at binubura ang orihinal.
