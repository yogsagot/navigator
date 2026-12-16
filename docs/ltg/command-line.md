# Navigator palaišona

Komanda ir `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` i `RIGHT` ir direktorejis, kuruos attaisās divi paneli. Ar vīnu abi attaisās tī; bez nivīnys abi
attaisās tagadejā direktorejā. Kotra var byut cyta vītys, na diska, adrese, pīmāram `sftp://user@host/dir` voi `trash:///`, voi taidu, kū dalikuo [spraudnis](plugins.md), pīmāram `ftp://host/`; sk.
[Cytys vītys, na disks](drives.md).

Komandrindys opceja ir spākā viņ tai sesejai. Tei vaira par [īstatejumim](settings.md) i nikod nateik īraksteita
atpakaļ tūs.

## Faili i vītys

| Opceja | Kū tei dora |
|---|---|
| `-e FILE`, `--edit FILE` | Pyrmuo suokumā attaisa failu [redaktorā](editor.md). Var dūt vairuok reižu vairuokim failim. Vuords, kura vēļ nav, teik izveiduots, kod saglobuoj |
| `--config PATH` | Lasa i saglobuoj īstatejumus cytā failā, na `~/.config/navigator/navigator.ini` |
| `--database PATH` | Tur viesturis i gruomotzeimis cytā failā, na `~/.local/state/navigator/navigator.db` |
| `--version` | Izdruka versiju i kuruos Navigator kopejis ir instalātys, i izīt |

Faili, kas ir blakus `navigator.ini` -- [lītuotuoja izvieļne i failu asociacejis](user-menu.md), taustenu
pīsaistis, kruosu paletu -- nakustās ar `--config`: tī palīk `~/.config/navigator`.

## Kruosys i rokstzeimis

| Opceja | Kū tei dora |
|---|---|
| `--theme NAME` | Lītoj cytu kruosu shemu |
| `--list-themes` | Izdruka kruosu shemu vuordus i izīt |
| `--palette dos` | Ruoda kotru kruosu tai, kai DOS Navigator VGA korte, lai kaida byutu terminala pošu kruosu shema |
| `--palette terminal` | Atstuoj sešpadsmit kruosys terminala pošys kruosu shemai |
| `--reprogram-palette` | Īstoda terminala sešpadsmit kruosys iz DOS, kamār Navigator struoduoj, terminalam, kam kruosu cytaiž nasagateik nūruodeit |
| `--colors DEPTH` | Cik kruosu terminals ruoda: `mono`, `8`, `16`, `256` voi `truecolor`. `auto` vadzās pa `$COLORTERM` i `$TERM` |
| `--glyphs SET` | Kuruos rokstzeimis terminala fonts zeimej: `ascii` zeimej rūmus ar `+` i `-`, `unicode` zeimej kasteitis, `nerd` pīvīnoj ikonu pi kotra faila vuorda Nerd Font fontam. `auto` nūmaneļ |
| `--marks LOOK` | Kai izaver atzeimes lauki i izlūsis pogys: `dos` ir `[X]` i `(•)`, `brackets` ir `[✓]` i `(●)`, `boxes` ir bez ryndzem |
| `--charset NAME` | Termināla, kas nav UTF-8, rokstzeimu kūplekts, pīmāram `koi8-r`, `cp866` voi `iso8859-2`. Bez tuo lītoj lokales |
| `--graphics HOW` | Kai skotuojs zeimej attālu: `kitty`, `sixel`, voi `none`, lai ruodeitu juo baitus. Bez tuo terminalu vaicoj |
| `--no-dim-modal` | Atstuoj tū, kas ir aiz dialoga lūga, pylnā kruosā, na bolynuotu; `--dim-modal` atjaunoj tū |

[Tausteni i kruosys](customizing.md#kruosys) satur vairuok par kruosu shemom.

## Volūda i virzīņs

| Opceja | Kū tei dora |
|---|---|
| `--language CODE` | Viersrokstu i paziņuojumu volūda, pīmāram `lv`, `ru`, `ja` voi `en`. Bez tuos lītoj īstatejumu *Volūda*, cytaiž `$LANG` |
| `--direction auto` | Spīgeļoj ekranu, ka volūda teik raksteita nu lobuos iz kreisū, pīmāram ebreju voi arabu. Bez opcejis lītoj īstatejumu *Teksta virzīņs*, kas suokumā ir tys |
| `--direction rtl` | Spīgeļoj ekranu lai kaida byutu volūda, lai tys lasāms nu lobuos iz kreisū |
| `--direction ltr` | Nikod naspīgeļoj ekranu |
| `--bidi app` | Navigator pats izkuortoj tekstu, kas raksteits nu lobuos iz kreisū, pyrma syuteišonys. Bez opcejis terminals teik atpazeits i izavielāts pareizais veids |
| `--bidi words` | Kotrs vuords, kas raksteits nu lobuos iz kreisū, teik syuteits apgrīzts terminalam, pīmāram kitty, kas tū apgrīž atpakaļ |

Tuos pošys izvielis ir īstatejumu lopā [Saskarne](settings.md#saskarne).

## Kod kas īt greizi

| Opceja | Kū tei dora |
|---|---|
| `--on-error dialog` | Nagaideita klaida ruoda lūgu ar juos detaļom, i vari turpynuot |
| `--on-error crash` | Nagaideita klaida izslēdz Navigator i izdruka juos detaļys |

Jebkurā gadīnī klaida teik pīvīnota `errors.log` failam blakus datubazei: `~/.local/state/navigator` voi
direktorejā, kuru nūruoda `--database`. Tū pošu izvieli dūd īstatejumu lopa [Sistema](settings.md#sistema).

## Navigator vydā

`nav` īraksteišona Navigator pošā komandrindā naizpylda ūtru kopiju: tys pasoka, ka Navigator jau
struoduoj i ka `Ctrl+O` atgrīž pi tuo.
