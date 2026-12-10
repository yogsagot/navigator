# Pagsisimula ng Navigator

Ang utos ay `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

Ang `LEFT` at `RIGHT` ay ang mga direktoryong binubuksan ng dalawang panel. Kung isa lamang ang ibinigay, pareho silang magbubukas doon; kung wala,
pareho silang magbubukas sa kasalukuyang direktoryo. Alinman sa dalawa ay maaaring address ng lugar na hindi disk, gaya ng `sftp://user@host/dir` o `trash:///`, o isang idinadagdag ng [plugin](plugins.md), gaya ng `ftp://host/`;
tingnan ang
[Mga lugar na hindi disk](drives.md).

Ang opsyong ibinigay sa command line ay may bisa para sa sesyong iyon lamang. Nangingibabaw ito sa mga
[setting](settings.md) at hindi kailanman isinusulat pabalik sa mga ito.

## Mga file at lugar

| Opsyon | Ano ang ginagawa nito |
|---|---|
| `-e FILE`, `--edit FILE` | Binubuksan ang file sa [editor](editor.md) sa simula. Ibigay ito nang higit sa isang beses para sa mas maraming file. Ang pangalang wala pa ay gagawin kapag nag-save ka |
| `--config PATH` | Binabasa at sine-save ang mga setting sa ibang file kaysa sa `~/.config/navigator/navigator.ini` |
| `--database PATH` | Iniingatan ang mga history at bookmark sa ibang file kaysa sa `~/.local/state/navigator/navigator.db` |
| `--version` | Ipinapakita ang bersyon at kung aling kopya ng Navigator ang naka-install, at lumalabas |

Ang mga file na nasa tabi ng `navigator.ini` -- ang [user menu at mga file association](user-menu.md), ang mga key
binding, ang mga palette -- ay hindi lumilipat kasama ng `--config`: nananatili sila sa `~/.config/navigator`.

## Mga kulay at karakter

| Opsyon | Ano ang ginagawa nito |
|---|---|
| `--theme NAME` | Gumagamit ng ibang color scheme |
| `--list-themes` | Ipinapakita ang mga pangalan ng mga color scheme, at lumalabas |
| `--palette dos` | Ipinapakita ang bawat kulay gaya ng ipinakita ng VGA card ng DOS Navigator, anuman ang sariling color scheme ng terminal |
| `--palette terminal` | Iniiwan ang labing-anim na kulay sa sariling color scheme ng terminal |
| `--reprogram-palette` | Itinatakda ang labing-anim na kulay ng terminal sa mga kulay ng DOS habang tumatakbo ang Navigator, para sa terminal na hindi mabibigyan ng mga kulay sa ibang paraan |
| `--colors DEPTH` | Ilang kulay ang ipinapakita ng terminal: `mono`, `8`, `16`, `256` o `truecolor`. Ang `auto` ay ayon sa `$COLORTERM` at `$TERM` |
| `--glyphs SET` | Aling mga karakter ang iginuguhit ng font ng terminal: ang `ascii` ay gumuguhit ng mga frame gamit ang `+` at `-`, ang `unicode` ay gumuguhit ng mga kahon, ang `nerd` ay nagdaragdag ng icon sa tabi ng bawat pangalan ng file para sa Nerd Font. Ang `auto` ay humuhula |
| `--marks LOOK` | Hitsura ng mga check box at radio button: ang `dos` ay `[X]` at `(•)`, ang `brackets` ay `[✓]` at `(●)`, ang `boxes` ay walang bracket |
| `--charset NAME` | Ang character set ng terminal na hindi UTF-8, gaya ng `koi8-r`, `cp866` o `iso8859-2`. Kung wala, ginagamit ang sa locale |
| `--graphics HOW` | Paano gumuguhit ng larawan ang viewer: `kitty`, `sixel`, o `none` para ipakita ang mga byte nito. Kung wala, tinatanong ang terminal |
| `--no-dim-modal` | Iniiwan sa buong kulay ang nasa likod ng dialog box, sa halip na malabo; ibinabalik ito ng `--dim-modal` |

May higit pang tungkol sa mga tema ang [Mga key at kulay](customizing.md#mga-kulay).

## Wika at direksyon

| Opsyon | Ano ang ginagawa nito |
|---|---|
| `--language CODE` | Ang wika ng mga caption at mensahe, gaya ng `lv`, `ru`, `ja` o `en`. Kung wala, ginagamit ang *Language* ng mga setting, kung hindi ay ang `$LANG` |
| `--direction auto` | I-mirror ang screen kapag isinusulat ang wika mula kanan pakaliwa, gaya ng Hebrew o Arabic. Kung walang opsyon, ginagamit ang *Direksyon ng teksto* ng mga setting, na nagsisimula sa ganito |
| `--direction rtl` | I-mirror ang screen anuman ang wika, para mabasa ito mula kanan pakaliwa |
| `--direction ltr` | Huwag kailanman i-mirror ang screen |
| `--bidi app` | Ang Navigator mismo ang nag-aayos ng tekstong kanan-pakaliwa bago ito ipadala. Kung walang opsyon, kinikilala ang terminal at pinipili ang tamang paraan |
| `--bidi words` | Ipinapadala nang baligtad ang bawat salitang kanan-pakaliwa, para sa terminal na gaya ng kitty na nagbabaligtad muli nito |

Nasa pahinang [Interface](settings.md#interface) din ng mga setting ang mga parehong pagpipilian.

## Kapag may nagkamali

| Opsyon | Ano ang ginagawa nito |
|---|---|
| `--on-error dialog` | Ang hindi inaasahang error ay nagpapakita ng kahon na may detalye nito, at maaari kang magpatuloy |
| `--on-error crash` | Ang hindi inaasahang error ay nagpapalabas sa Navigator at ipinapakita ang detalye nito |

Sa alinmang kaso, idinaragdag ang error sa `errors.log`, sa tabi ng database: sa `~/.local/state/navigator`, o sa
direktoryong pinangalanan ng `--database`. Ang pahinang [Sistema](settings.md#sistema) ng mga setting ay may parehong pagpipilian.

## Sa loob ng Navigator

Ang pag-type ng `nav` sa sariling command line ng Navigator ay hindi nagsisimula ng pangalawang kopya: sinasabi nitong tumatakbo
na ang Navigator at na ibinabalik ka ng `Ctrl+O` dito.
