# SMB (Windows share)

Binubuksan ng SMB plugin sa isang panel ang mga file ng isang Windows o Samba share: i-browse ang mga ito, tingnan at i-edit ang mga file, at kopyahin ang mga ito papasok at palabas gamit ang `F5`. Kailangan nito ang Python package na `smbprotocol`, na kasamang nai-install kapag ini-install ang plugin.

## Pagbubukas ng share

Ang `Mga Utility > Link > SMB (Windows share)...` (o ang *SMB* sa ilalim ng *Link* sa kahon ng `Alt+F1`/`Alt+F2`) ay nagbubukas ng link manager gaya ng sa ibang mga protocol (ang pahinang *Mga koneksyon* ng Help). Ang unang pangalan sa linyang *Share/dir* ay ang share, at ang kasunod nito ay isang direktoryo sa loob nito: `public/docs`. Kapag iniwang walang laman, inililista ng panel ang mga share ng server.

Hinihingi ang password kapag kailangan ito ng server, at maaari itong ingatan sa keyring ng desktop. Kapag walang *Login*, kumokonekta ang Navigator bilang guest, o gamit ang Kerberos ticket na mayroon ka na.

Mula sa command line: `nav smb://user@server/share/dir`.

## Ano ang gumagana

Gumagana ang paglilista, pagtingin, pag-edit, pagkopya papasok at palabas, paggawa ng mga direktoryo, pagpapalit ng pangalan at pagbura gaya ng sa disk. Hindi ipinapakita o binabago ang mga permiso ng Windows.
