# Navigator-y başlatmak

Buýruk `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` we `RIGHT` iki paneliň açylýan bukjalary. Biri berilse, iki panel hem şol ýerde açylýar; hiç biri berilmese,
ikisi hem häzirki bukjada açylýar. Haýsy hem bolsa biri diskden başga ýeriň salgysy bolup biler, meselem
`sftp://user@host/dir` ýa-da `trash:///`, ýa-da bir [plaginiň](plugins.md) goşýan salgysy, meselem `ftp://host/`; seret
[Diskden başga ýerler](drives.md).

Buýruk setirinde berlen opsiýa diňe şol sessiýa üçin ýaramly. Ol [sazlamalardan](settings.md) ileri geçýär we hiç wagt
olara yzyna ýazylmaýar.

## Faýllar we ýerler

| Opsiýa | Näme edýär |
|---|---|
| `-e FILE`, `--edit FILE` | Faýly başlanda [redaktorda](editor.md) açýar. Köp faýl üçin birnäçe gezek beriň. Entek ýok at saklanda döredilýär |
| `--config PATH` | Sazlamalary `~/.config/navigator/navigator.ini`-den başga faýldan okaýar we şol faýla saklaýar |
| `--database PATH` | Taryhlary we belliklerini `~/.local/state/navigator/navigator.db`-den başga faýlda saklaýar |
| `--version` | Wersiýany we Navigator-yň haýsy nusgasynyň gurlandygyny çap edýär we çykýar |

`navigator.ini`-niň ýanyndaky faýllar -- [ulanyjy menýusy we faýl baglanyşyklary](user-menu.md), düwme
baglamalary, palitralar -- `--config` bilen göçmeýär: olar `~/.config/navigator`-da galýar.

## Reňkler we nyşanlar

| Opsiýa | Näme edýär |
|---|---|
| `--theme NAME` | Başga reňk shemasyny ulanýar |
| `--list-themes` | Reňk shemalarynyň atlaryny çap edýär we çykýar |
| `--palette dos` | Terminalyň öz reňk shemasyna seretmän, her reňki DOS Navigator-yň VGA kartasy görkezişi ýaly görkezýär |
| `--palette terminal` | On alty reňki terminalyň öz reňk shemasyna goýýar |
| `--reprogram-palette` | Navigator işleýän wagty terminalyň on alty reňkini DOS-yňkylara goýýar, reňki başga usul bilen berip bolmaýan terminal üçin |
| `--colors DEPTH` | Terminalyň näçe reňk görkezýänini aýdýar: `mono`, `8`, `16`, `256` ýa-da `truecolor`. `auto` `$COLORTERM` we `$TERM` boýunça kesgitleýär |
| `--glyphs SET` | Terminalyň şrifti haýsy nyşanlary çekýär: `ascii` çarçuwalary `+` we `-` bilen çekýär, `unicode` gutular çekýär, `nerd` Nerd Font üçin her faýl adynyň ýanyna nyşan goşýar. `auto` çaklaýar |
| `--marks LOOK` | Belgi gutularynyň we radio düwmeleriň görnüşi: `dos` `[X]` we `(•)`, `brackets` `[✓]` we `(●)`, `boxes` ýaýsyz |
| `--charset NAME` | UTF-8 däl terminalyň nyşan toplumy, meselem `koi8-r`, `cp866` ýa-da `iso8859-2`. Ol bolmasa lokalyňky ulanylýar |
| `--graphics HOW` | Görüji suraty nähili çekýär: `kitty`, `sixel`, ýa-da baýtlaryny görkezmek üçin `none`. Ol bolmasa terminaldan soralýar |
| `--no-dim-modal` | Dialog penjiresiniň aňyrsyndakyny solgun däl-de, doly reňkde galdyrýar; `--dim-modal` ony ýene açýar |

[Düwmeler we reňkler](customizing.md#reňkler) temalar barada has köp aýdýar.

## Dil we ugur

| Opsiýa | Näme edýär |
|---|---|
| `--language CODE` | Ýazgylaryň we habarlaryň dili, meselem `lv`, `ru`, `ja` ýa-da `en`. Ol bolmasa sazlamalaryň *Dil* bahasy, ol hem ýok bolsa `$LANG` ulanylýar |
| `--direction auto` | Dil sagdan çepe ýazylanda, meselem ýewreý ýa-da arap, ekrany aýna ýaly öwürýär. Opsiýa bolmasa sazlamalaryň *Tekst ugry* ulanylýar, ol başda şu bolýar |
| `--direction rtl` | Dile seretmän ekrany aýna ýaly öwürýär, şonda ol sagdan çepe okalýar |
| `--direction ltr` | Ekrany hiç wagt aýna ýaly öwürmeýär |
| `--bidi app` | Navigator sagdan çepe tekstini ibermezden ozal özi ýerleşdirýär. Opsiýa bolmasa terminal tanalýar we dogry usul saýlanýar |
| `--bidi words` | Sagdan çepe her söz ters iberilýär, ony ýene öwürýän kitty ýaly terminal üçin |

Şol saýlawlar sazlamalaryň [Interfeýs](settings.md#interfeýs) sahypasynda hem bar.

## Bir zat ýalňyş gidende

| Opsiýa | Näme edýär |
|---|---|
| `--on-error dialog` | Garaşylmadyk ýalňyşlyk jikme-jiklikleri bilen dialog görkezýär, siz dowam edip bilýärsiňiz |
| `--on-error crash` | Garaşylmadyk ýalňyşlyk Navigator-y ýapýar we jikme-jiklikleri çap edýär |

Iki halatda hem ýalňyşlyk maglumat bazasynyň ýanyndaky `errors.log`-a goşulýar: `~/.local/state/navigator`-da ýa-da
`--database`-iň görkezen bukjasynda. Sazlamalaryň [Ulgam](settings.md#ulgam) sahypasynda şol saýlaw bar.

## Navigator-yň içinde

Navigator-yň öz buýruk setirinde `nav` ýazmak ikinji nusgany başlatmaýar: ol Navigator-yň eýýäm işleýändigini we
`Ctrl+O`-nyň ony yzyna getirýändigini aýdýar.
