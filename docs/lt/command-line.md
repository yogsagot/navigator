# Navigator paleidimas

Komanda yra `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` ir `RIGHT` yra katalogai, kuriuose atsidaro du skydeliai. Nurodžius vieną, abu skydeliai atsidaro jame;
nenurodžius nė vieno, abu atsidaro dabartiniame kataloge. Bet kuris gali būti kitos vietos nei diskas adresas,
pavyzdžiui, `sftp://user@host/dir` ar `trash:///`, ar [papildinio](plugins.md) pridėtas adresas, kaip `ftp://host/`; žr.
[Kitos vietos nei diskas](drives.md).

Komandų eilutėje nurodyta parinktis galioja tik tai sesijai. Ji viršija [nustatymus](settings.md) ir niekada į
juos neįrašoma.

## Failai ir vietos

| Parinktis | Ką daro |
|---|---|
| `-e FILE`, `--edit FILE` | Pradžioje atveria failą [redaktoriuje](editor.md). Nurodykite kelis kartus, jei failų daugiau. Dar neegzistuojantis vardas sukuriamas įrašant |
| `--config PATH` | Skaito ir įrašo nustatymus kitame faile nei `~/.config/navigator/navigator.ini` |
| `--database PATH` | Laiko istorijas ir žymeles kitame faile nei `~/.local/state/navigator/navigator.db` |
| `--version` | Išspausdina versiją ir kuri Navigator kopija įdiegta, ir baigia darbą |

Failai, esantys šalia `navigator.ini` -- [naudotojo meniu ir failų susiejimai](user-menu.md), klavišų
priskyrimai, paletės -- su `--config` neperkeliami: jie lieka `~/.config/navigator`.

## Spalvos ir simboliai

| Parinktis | Ką daro |
|---|---|
| `--theme NAME` | Naudoja kitą spalvų schemą |
| `--list-themes` | Išspausdina spalvų schemų pavadinimus ir baigia darbą |
| `--palette dos` | Rodo kiekvieną spalvą taip, kaip ją rodė DOS Navigator VGA plokštė, kad ir kokia būtų paties terminalo spalvų schema |
| `--palette terminal` | Palieka šešiolika spalvų paties terminalo spalvų schemai |
| `--reprogram-palette` | Kol veikia Navigator, nustato terminalo šešiolika spalvų kaip DOS, skirta terminalui, kuriam kitaip spalvų nustatyti negalima |
| `--colors DEPTH` | Kiek spalvų rodo terminalas: `mono`, `8`, `16`, `256` ar `truecolor`. `auto` sprendžia pagal `$COLORTERM` ir `$TERM` |
| `--glyphs SET` | Kokius simbolius piešia terminalo šriftas: `ascii` rėmelius piešia `+` ir `-`, `unicode` piešia langelius, `nerd` prideda piktogramą prie kiekvieno failo vardo Nerd šriftui. `auto` spėja |
| `--marks LOOK` | Kaip atrodo žymimieji langeliai ir perjungikliai: `dos` yra `[X]` ir `(•)`, `brackets` yra `[✓]` ir `(●)`, `boxes` be skliaustų |
| `--charset NAME` | Ne UTF-8 terminalo simbolių rinkinys, pavyzdžiui, `koi8-r`, `cp866` ar `iso8859-2`. Be jo naudojamas lokalės |
| `--graphics HOW` | Kaip peržiūra piešia paveikslėlį: `kitty`, `sixel` arba `none`, kad būtų rodomi jo baitai. Be jo paklausiama terminalo |
| `--no-dim-modal` | Palieka tai, kas už dialogo lango, visa spalva, o ne blankiai; `--dim-modal` vėl tai įjungia |

[Klavišai ir spalvos](customizing.md#spalvos) turi daugiau apie temas.

## Kalba ir kryptis

| Parinktis | Ką daro |
|---|---|
| `--language CODE` | Užrašų ir pranešimų kalba, pavyzdžiui, `lv`, `ru`, `ja` ar `en`. Be jos naudojama nustatymų *Kalba*, o jei jos nėra -- `$LANG` |
| `--direction auto` | Atspindi ekraną, kai kalba rašoma iš dešinės į kairę, pavyzdžiui, hebrajų ar arabų. Be parinkties naudojama nustatymų *Teksto kryptis*, kuri iš pradžių yra tokia |
| `--direction rtl` | Atspindi ekraną kad ir kokia būtų kalba, kad jis būtų skaitomas iš dešinės į kairę |
| `--direction ltr` | Niekada neatspindi ekrano |
| `--bidi app` | Navigator pats išdėsto iš dešinės į kairę rašomą tekstą prieš jį siųsdamas. Be parinkties terminalas atpažįstamas ir pasirenkamas tinkamas būdas |
| `--bidi words` | Kiekvienas iš dešinės į kairę rašomas žodis siunčiamas apverstas, skirta terminalui, pavyzdžiui, kitty, kuris jį vėl apverčia |

Tie patys pasirinkimai yra nustatymų puslapyje [Sąsaja](settings.md#sąsaja).

## Kai kas nepavyksta

| Parinktis | Ką daro |
|---|---|
| `--on-error dialog` | Netikėta klaida parodo langą su jos išsamia informacija, ir galite tęsti |
| `--on-error crash` | Netikėta klaida užbaigia Navigator darbą ir išspausdina jos išsamią informaciją |

Kad ir kaip būtų, klaida pridedama į `errors.log` šalia duomenų bazės: `~/.local/state/navigator` arba
kataloge, kurį nurodo `--database`. Nustatymų puslapis [Sistema](settings.md#sistema) turi tą patį pasirinkimą.

## Navigator viduje

Surinkus `nav` paties Navigator komandų eilutėje, antra kopija nepaleidžiama: parodoma, kad Navigator jau
veikia ir kad į jį grįžti galima su `Ctrl+O`.
