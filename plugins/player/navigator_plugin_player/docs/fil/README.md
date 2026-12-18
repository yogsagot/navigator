# Player

Nagpapatugtog ang player plugin ng musika sa background habang nagtatrabaho ka: pumili ng mga kanta o buong directory
sa isang panel at i-play ang mga ito, at ipinapakita ng isang maliit na window ang queue. Gumagamit ito ng
[mpv](https://mpv.io), na kailangang naka-install (package na `mpv`); kung wala ito, naka-gray ang mga command at
sinasabi nila iyon.

## Pagpapatugtog

`Mga Utility > Mga plugin > I-play ang queue`, o ang right-click menu (sa ilalim ng *Mga Plugin*) ng isang sound file
o isang directory:

| Command | Ano ang ginagawa |
|---|---|
| *I-play ang napili* | Pinapatugtog agad ang mga napiling file (o ang nasa ilalim ng cursor), kapalit ng nasa queue |
| *Idagdag sa queue* | Idinadagdag ang mga ito pagkatapos ng nasa queue; pinapatugtog ang mga ito kung walang tumutugtog |
| *Ipakita ang player* | Binubuksan ang window ng queue |
| *Ihinto* | Itinitigil ang pagtugtog at inaalisan ng laman ang queue |

Pinapatugtog nang buo ang isang directory, kasama ang lahat ng nasa loob nito. Pinapatugtog ang mga playlist (`.m3u`,
`.pls`, `.cue`) bilang ang listahang sila mismo.

## Ang player

Ipinapakita ng window kung ano ang tumutugtog, gaano na ito kalayo, ang volume, at ang queue (minamarkahan ng `▶` ang
track na tumutugtog). Kapag isinara ito, patuloy na tumutugtog ang musika; binubuksan itong muli ng
*Ipakita ang player*. Ang mga key nito:

| Key | Ano ang ginagawa nito |
|---|---|
| `Space` | I-pause, o i-play muli |
| `Enter` | I-play ang track sa ilalim ng cursor |
| `Ctrl+Right` / `Ctrl+Left` | Susunod / nakaraang track |
| `Right` / `Left` | Lumaktaw pasulong / pabalik (5 segundo) |
| `Gray +` / `Gray -` | Lakasan / hinaan ang volume |
| `Ins` | Idagdag sa queue ang napili sa panel |
| `Del` | Alisin sa queue ang track sa ilalim ng cursor |

Nasa *Player* menu ng window din ang mga ito, at mapapalitan ang mga key sa
`Mga opsyon > Configuration > Mga key binding`.

## Kapag nagsara ang Navigator

Humihinto ang musika. Kapag naka-off ang `stop_on_exit`, patuloy itong tumutugtog, at ipagpapatuloy ng susunod na
Navigator ang parehong queue.

## Mga setting

Sa `navigator.ini`, sa ilalim ng `[plugin_player]`:

| Setting | Ano ang ginagawa |
|---|---|
| `enter_plays` | Pinapatugtog ng `Enter` ang isang sound file, kapalit ng sinasabi ng `extensions.ini` (naka-off sa simula) |
| `stop_on_exit` | Humihinto ang musika kapag nagsara ang Navigator (naka-on sa simula) |
| `mpv_options` | Kung ano ang ibinibigay sa mpv sa pagsisimula (`--no-video` sa simula: tunog lang) |
| `seek_seconds` | Gaano kalayo lumalaktaw ang `Left` at `Right` (5) |
