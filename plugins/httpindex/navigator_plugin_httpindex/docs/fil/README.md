# Mga HTTP na direktoryo

Binubuksan ng plugin na Mga HTTP na direktoryo sa isang panel ang listahan ng direktoryo ng isang web server: ang mga pahinang ginagawa ng Apache, nginx, lighttpd, Caddy o `python -m http.server` para sa isang direktoryo, gaya ng mirror ng isang distribusyon, ng mga download ng isang build server o ng shared folder ng isang kasamahan. Inililista ang mga file nito gaya ng sa isang direktoryo. Tinitingnan ng `F3` ang isa, kinokopya ng `F5` ang mga file mula roon papunta sa kabilang panel, at pumapasok ang `Enter` sa isang direktoryo.

## Pagbubukas ng isa

- `Mga Utility > Link > HTTP na direktoryo...`, o ang *HTTP na direktoryo...* sa ilalim ng *Link* sa kahon ng `Alt+F1`/`Alt+F2`:
  i-type ang address, gaya ng `https://mirror.example.org/pub/`.
- Sa command line sa pagsisimula: `nav https://mirror.example.org/pub/`.

Isinasara ito ng `Alt+H` (Diskonekta), gaya ng anumang link.

## Ano ang ipinapakita

Galing ang mga pangalan sa mga link ng pahina: entry ang bawat link sa isang bagay sa direktoryong iyon, at direktoryo ang nagtatapos sa `/`. Hindi isinasama ang mga link sa ibang lugar, ang mga link ng pahina para sa pag-uuri at ang parent na direktoryo nito. Ang oras at laki ay ang ipinapakita ng pahina. Maraming server ang nag-iikot ng laki (`12K`), kaya maaaring tantiya lamang ang mga laki sa panel; ang eksaktong laki ng server ang ginagamit sa pagtingin o pagkopya.

Binabasa ng `F3` ang malaking file nang paisa-isang bahagi kapag pinapayagan ito ng server, kaya agad na bumubukas ang malaking file. Kung hindi, kinukuha muna nang buo ang file. Walang maisusulat: naka-gray ang pagkopya papunta sa panel, pagbura, pagpapalit ng pangalan at paggawa ng mga direktoryo.

## Mga password

Kailangan ng login sa address ang server na humihingi ng password: `https://ann@files.example.org/private/`. Pagkatapos ay hihingin ng Navigator ang password, at itinatago ito ng *I-save sa keyring* sa keyring ng desktop. Ipinapadala lamang ito sa server na iyon, at hindi ipinapasa sa kung saan man mag-redirect ang server.

Mas mainam ang mga address na `https://` para sa anumang nangangailangan ng password: sa `http://`, dumaraan nang hindi naka-encrypt ang password.
