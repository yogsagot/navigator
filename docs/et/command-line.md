# Navigatori käivitamine

Käsk on `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` ja `RIGHT` on kataloogid, millel kaks paneeli avanevad. Ühe puhul avanevad mõlemad paneelid seal; ilma
nendeta avanevad mõlemad praegusel kataloogil. Kumbki võib olla ka muu koha kui ketta aadress, näiteks
`sftp://user@host/dir` või `trash:///`, või mõne [lisamooduli](plugins.md) lisatud aadress, nagu `ftp://host/`; vt
[Muud kohad peale ketta](drives.md).

Käsureal antud valik kehtib ainult selle seansi jaoks. See on tähtsam kui [seaded](settings.md) ja seda ei
kirjutata kunagi neisse tagasi.

## Failid ja kohad

| Valik | Mida see teeb |
|---|---|
| `-e FILE`, `--edit FILE` | Avab faili alguses [redaktoris](editor.md). Andke mitu korda, et avada mitu faili. Veel olematu nimi luuakse salvestamisel |
| `--config PATH` | Loeb ja salvestab seaded muus failis kui `~/.config/navigator/navigator.ini` |
| `--database PATH` | Hoiab ajalood ja järjehoidjad muus failis kui `~/.local/state/navigator/navigator.db` |
| `--version` | Trükib versiooni ja selle, milline Navigatori koopia on paigaldatud, ning väljub |

Failid, mis asuvad `navigator.ini` kõrval -- [kasutajamenüü ja failiseosed](user-menu.md), klahviseosed,
paletid -- ei liigu `--config`-iga kaasa: nad jäävad kataloogi `~/.config/navigator`.

## Värvid ja märgid

| Valik | Mida see teeb |
|---|---|
| `--theme NAME` | Kasutab teist värviskeemi |
| `--list-themes` | Trükib värviskeemide nimed ja väljub |
| `--palette dos` | Näitab iga värvi nii, nagu DOS Navigatori VGA-kaart seda näitas, olenemata terminali enda värviskeemist |
| `--palette terminal` | Jätab kuusteist värvi terminali enda värviskeemile |
| `--reprogram-palette` | Seab terminali kuusteist värvi Navigatori töö ajaks DOS-i omadeks, terminalile, millele värve muul viisil anda ei saa |
| `--colors DEPTH` | Mitu värvi terminal näitab: `mono`, `8`, `16`, `256` või `truecolor`. `auto` toetub muutujatele `$COLORTERM` ja `$TERM` |
| `--glyphs SET` | Milliseid märke terminali font joonistab: `ascii` joonistab raamid märkidega `+` ja `-`, `unicode` joonistab kaste, `nerd` lisab Nerd Fondi jaoks iga failinime kõrvale ikooni. `auto` arvab |
| `--marks LOOK` | Kuidas märkeruudud ja raadionupud välja näevad: `dos` on `[X]` ja `(•)`, `brackets` on `[✓]` ja `(●)`, `boxes` on ilma sulgudeta |
| `--charset NAME` | Terminali märgistik, kui see pole UTF-8, näiteks `koi8-r`, `cp866` või `iso8859-2`. Ilma selleta kasutatakse lokaadi oma |
| `--graphics HOW` | Kuidas vaatur pilti joonistab: `kitty`, `sixel` või `none` selle baitide näitamiseks. Ilma selleta küsitakse terminalilt |
| `--no-dim-modal` | Jätab dialoogiakna taga oleva täisvärvi, mitte tuhmi; `--dim-modal` lülitab selle tagasi sisse |

[Klahvid ja värvid](customizing.md#värvid) räägib teemadest rohkem.

## Keel ja suund

| Valik | Mida see teeb |
|---|---|
| `--language CODE` | Pealdiste ja teadete keel, näiteks `lv`, `ru`, `ja` või `en`. Ilma selleta kasutatakse seadete valikut *Keel*, muidu `$LANG` |
| `--direction auto` | Peegeldab ekraani, kui keelt kirjutatakse paremalt vasakule, näiteks heebrea või araabia keelt. Ilma valikuta kasutatakse seadete valikut *Teksti suund*, mis algab selle väärtusega |
| `--direction rtl` | Peegeldab ekraani keelest olenemata, nii et see loetakse paremalt vasakule |
| `--direction ltr` | Ei peegelda ekraani kunagi |
| `--bidi app` | Navigator paigutab paremalt vasakule kirjutatud teksti ise enne saatmist. Ilma valikuta tuntakse terminal ära ja valitakse õige viis |
| `--bidi words` | Iga paremalt vasakule kirjutatud sõna saadetakse tagurpidi, terminalile nagu kitty, mis pöörab selle uuesti ümber |

Samad valikud on seadete lehel [Liides](settings.md#liides).

## Kui midagi läheb valesti

| Valik | Mida see teeb |
|---|---|
| `--on-error dialog` | Ootamatu viga näitab selle üksikasjadega akent ja te saate jätkata |
| `--on-error crash` | Ootamatu viga lõpetab Navigatori töö ja trükib selle üksikasjad |

Mõlemal juhul lisatakse viga faili `errors.log` andmebaasi kõrval: kataloogis `~/.local/state/navigator` või
kataloogis, mille nimetab `--database`. Seadete leht [Süsteem](settings.md#süsteem) pakub sama valikut.

## Navigatori sees

`nav` tippimine Navigatori enda käsureal ei käivita teist koopiat: see ütleb, et Navigator juba töötab ja et
`Ctrl+O` viib sellesse tagasi.
