# Cron

Ipinapakita ng plugin na cron sa iisang window ang lahat ng tumatakbo ayon sa iskedyul sa computer na ito: ang sarili
mong crontab, ang mga crontab ng system (`/etc/crontab` at `/etc/cron.d`), at ang mga timer ng systemd, ang sa system
at ang sa iyo.

## Ang window

Binubuksan ito ng `Mga utility > Mga plugin > Mga cron job at timer...`. Ang bawat row ay isang job o isang timer,
nauuna ang susunod na tatakbo:

| Column | Ano ang ipinapakita nito |
|---|---|
| *Susunod* | Kung kailan ito susunod na tatakbo, kinuwenta mula sa iskedyul (para sa timer, ayon sa sinasabi ng systemd); `@reboot` para sa job na tumatakbo sa pag-start |
| *Iskedyul* | Ang iskedyul ng cron (`*/15 * * * *`, `@daily`), o *timer* |
| *User* | Kung bilang sino ito tumatakbo |
| *Mula sa* | `crontab` para sa iyo, ang pangalan ng file ng system, o ang unit ng timer (*(iyo)* para sa sarili mo) |
| *Utos* | Kung ano ang tumatakbo, o ang service na sinisimulan ng isang timer |

Sinasabi ng tooltip ng isang row kung kailan huling tumakbo ang isang timer, at kung saang linya ng aling file
naroon ang isang job. Malabo ang job na hindi na muling tatakbo ayon sa iskedyul nito. Binabasa muli ng `Ctrl+R`
ang lahat.

## Mga key

| Key | Ano ang ginagawa nito |
|---|---|
| `F4`, `Enter` | *I-edit*: ang crontab mo, o ang file ng system kung saan naroon ang job, sa editor ng Navigator |
| `Ins` | *Bago*: ang crontab mo sa editor, may linyang nagsasabi kung paano isinusulat ang isang job |
| `F3` | *Log*: ang journal ng service ng isang timer, sinusundan sa viewer (isinusulat ng cron ang output ng mga job nito sa log ng system, o ipinapadala ito sa mail) |
| `F5` | *Patakbuhin ngayon*: sinisimulan agad ang service ng isang timer; inilalagay ang utos ng isang cron job sa command line para basahin at patakbuhin mo |

## Pag-edit ng crontab mo

Binubuksan ng `F4` sa isa sa mga job mo (o ng `Ins`) ang crontab mo sa editor. Kapag sine-save mo ito (`F2`),
ini-install ito gamit ang `crontab`, at binabasa itong muli ng window. Kung tanggihan ito ng cron -- may mali sa isang
iskedyul --, ipinapakita ang sinabi ng cron at walang nagbabago: ayusin ang linya at i-save muli.

Binubuksan ang mga crontab ng system nang ganoon lang; kailangan ng root para i-save ang mga ito, na iniaalok ng editor
(*Bilang root*). Ang timer ay isang unit ng systemd: i-edit ito sa `Mga utility > Mga plugin > Mga service` (`F4`).
