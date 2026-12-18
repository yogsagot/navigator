# FTP

Binubuksan ng FTP plugin sa isang panel ang mga file ng isang FTP o FTPS server: i-browse ang mga ito, tingnan at i-edit ang mga file, at kopyahin ang mga ito papasok at palabas gamit ang `F5`. Wala itong kailangang i-install: bahagi ng Python ang FTP.

## Pagbubukas ng server

Ang `Mga Utility > Link > FTP...` (o ang *FTP* sa ilalim ng *Link* sa kahon ng `Alt+F1`/`Alt+F2`) ay nagbubukas ng link manager gaya ng sa ibang mga protocol (ang pahinang *Mga koneksyon* ng Help), na may isa pang linya:

- *I-encrypt gamit ang TLS (FTPS)*: kapag naka-tick, dumadaan sa TLS ang session at ang data (`ftps://`); kapag hindi, karaniwang FTP
  (`ftp://`). Nagsisimulang hindi naka-tick ang bagong link.

Kapag iniwang walang laman ang *Login*, papasok bilang anonymous. Hinihingi ang password kapag kailangan ito ng server, at maaari itong ingatan sa keyring ng desktop.

Mula sa command line: `nav ftp://user@host/dir`, o `nav ftps://host/`.

## Ano ang gumagana

Gumagana ang paglilista, pagtingin, pag-edit, pagkopya papasok at palabas, paggawa ng mga direktoryo, pagpapalit ng pangalan, pagbura at pagpapalit ng mga permiso gaya ng sa disk. Ang server na naglilista ng mga file nito gamit ang `MLSD` ay nagbibigay ng eksaktong oras ng mga ito; ang `LIST` ng mas lumang server ay binabasa sa abot ng makakaya. Muling binubuo ang koneksyong pinutol ng server.
