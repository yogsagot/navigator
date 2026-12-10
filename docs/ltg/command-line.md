# Navigator palaišona

Komanda ir `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` un `RIGHT` ir direktorejis, kuruos attaisās divi paneli. Ar vīnu abi attaisās tī; bez nivīnys abi
attaisās tagadejā direktorejā. Kotra var byut cyta vītys, na diska, adrese, pīmāram `sftp://user@host/dir` voi `trash:///`, voi taidu, kū dalikuo [spraudnis](plugins.md), pīmāram `ftp://host/`; sk.
[Cytys vītys, na disks](drives.md).

Komandrindys opceja ir spākā viņ tai sesijai. Tei vaira par [īstatejumim](settings.md) un nikod nateik īraksteita
atpakaļ tūs.

## Faili un vītys

| Opceja | Kū tei dora |
|---|---|
| `-e FILE`, `--edit FILE` | Pyrmuo suokumā attaisa failu [redaktorā](editor.md). Var dūt vairuok reižu vairuokim failim. Vuords, kura vēļ nav, teik izveidots, kad saglobuoj |
| `--config PATH` | Lasa un saglobuoj īstatejumus cytā failā, na `~/.config/navigator/navigator.ini` |
| `--database PATH` | Tur viesturis un gruomotzeimis cytā failā, na `~/.local/state/navigator/navigator.db` |
| `--version` | Izdruka versiju un kuru Navigator kopiju ir īinstaleiti, un izīt |

Faili, kas ir blakus `navigator.ini` -- [lītuotuoja izvēlne un failu asociacejis](user-menu.md), taustenu
pīsaistis, krosu paletu -- nakustās ar `--config`: tī paliek `~/.config/navigator`.

## Kruosys un rokstzeimis

| Opceja | Kū tei dora |
|---|---|
| `--theme NAME` | Lītoj cytu krosu shemu |
| `--list-themes` | Izdruka krosu shemu vuordus un izīt |
| `--palette dos` | Ruoda kotru krosu tai, kai DOS Navigator VGA korte, lai kaida byutu termināla pošu krosu shema |
| `--palette terminal` | Atstoj sešpadsmit krosys termināla pošys krosu shemai |
| `--reprogram-palette` | Īstata termināla sešpadsmit krosys uz DOS, kamēr Navigator struoduoj, terminālam, kam krosu cytaiž nasagateik nūruodeit |
| `--colors DEPTH` | Cik krosu termināls ruoda: `mono`, `8`, `16`, `256` voi `truecolor`. `auto` vadzās pa `$COLORTERM` un `$TERM` |
| `--glyphs SET` | Kuras rokstzeimis termināla fonts zeimoj: `ascii` zeimoj rūmus ar `+` un `-`, `unicode` zeimoj kasteitis, `nerd` pīvīnoj ikonu pi kotra faila vuorda Nerd Font fontam. `auto` nūmaneļ |
| `--marks LOOK` | Kai izaver atzeimes lauki un izlūsis pogys: `dos` ir `[X]` un `(•)`, `brackets` ir `[✓]` un `(●)`, `boxes` ir bez ryndzem |
| `--charset NAME` | Termināla, kas nav UTF-8, rokstzeimu kūplekts, pīmāram `koi8-r`, `cp866` voi `iso8859-2`. Bez tuo lītoj lokales |
| `--graphics HOW` | Kai skotuojs zeimoj attālu: `kitty`, `sixel`, voi `none`, lai ruodeitu juo baitus. Bez tuo terminalu vaicoj |
| `--no-dim-modal` | Atstoj tū, kas ir aiz dialoga lūga, pylnā krosā, na bolynuotu; `--dim-modal` atjauj tū |

[Taustini un kruosys](customizing.md#kruosys) satur vairuok par krosu shemom.

## Volūda un virzīņs

| Opceja | Kū tei dora |
|---|---|
| `--language CODE` | Virsrokstu un pazinuojumu volūda, pīmāram `lv`, `ru`, `ja` voi `en`. Bez tuos lītoj īstatejumu *Volūda*, cytaiž `$LANG` |
| `--direction auto` | Spīgeļoj ekranu, ka volūda teik rakstēta nu lobuos iz kreisū, pīmāram ebreju voi arabu. Bez opcejis lītoj īstatejumu *Teksta virzīņs*, kas suokumā ir tys |
| `--direction rtl` | Spīgeļoj ekranu lai kaida byutu volūda, lai tys lasāms nu lobuos iz kreisū |
| `--direction ltr` | Nikod nespīgeļoj ekranu |
| `--bidi app` | Navigator pats izkōrtoj tekstu, kas rakstēts nu lobuos iz kreisū, pyrms sūteišonys. Bez opcejis termināls teik atpazeits un izavielāts pareizais veids |
| `--bidi words` | Kotrs vuords, kas rakstēts nu lobuos iz kreisū, teik sūteits apgrīzts terminālam, pīmāram kitty, kas tū apgrīž atpakaļ |

Tuos pošys izvēles ir īstatejumu lopā [Saskarne](settings.md#saskarne).

## Kod kas īt greizi

| Opceja | Kū tei dora |
|---|---|
| `--on-error dialog` | Nagaideita klaida ruoda lūgu ar juos detaļom, un vari turpynuot |
| `--on-error crash` | Nagaideita klaida izslēdz Navigator un izdruka juos detaļys |

Jebkurā gadīnī klaida teik pīvīnota `errors.log` failam blakus datubazei: `~/.local/state/navigator` voi
direktorejā, kuru nūruoda `--database`. Tū pašu izvēli dūd īstatejumu lopa [Sistema](settings.md#sistema).

## Navigator vydā

`nav` īraksteišona Navigator pošā komandrindā naizpilda ūtru kopiju: tys pasaka, ka Navigator jau
struoduoj un ka `Ctrl+O` atgrīž pi tuo.
