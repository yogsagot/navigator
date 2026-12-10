# Destpêkirina Navigator

Ferman `nav` e:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` û `RIGHT` peldankên ku du panel li ser vedibin in. Bi yekê, her du li wir vedibin; bêyî yekê, her du li peldanka heyî vedibin. Her yek dikare navnîşana cihekî ji dîskê cuda be, mîna `sftp://user@host/dir` an `trash:///`, an yeka ku [pêvekek](plugins.md) lê zêde dike, mîna `ftp://host/`; li [Cihên ji dîskê cuda](drives.md) binêrin.

Vebijarkek ku li ser rêza fermanê hatiye dayîn tenê ji bo wê rûniştinê derbasdar e. Ew ji [mîhengan](settings.md) pêşdetir e û tu car li wan nayê nivîsandin.

## Pel û cih

| Vebijark | Çi dike |
|---|---|
| `-e FILE`, `--edit FILE` | Pelê di destpêkê de di [edîtorê](editor.md) de vedike. Ji bo pelên zêdetir wê zêdetir caran bidin. Navê ku hê tune ye gava hûn tomar bikin tê çêkirin |
| `--config PATH` | Mîhengan di pelekî din de dixwîne û tomar dike ne `~/.config/navigator/navigator.ini` |
| `--database PATH` | Dîrok û nîşanan di pelekî din de dihêle ne `~/.local/state/navigator/navigator.db` |
| `--version` | Guhertoyê û kîjan kopiya Navigator hatiye sazkirin çap dike, û derdikeve |

Pelên ku li kêleka `navigator.ini` ne -- [menuya bikarhêner û girêdanên pelan](user-menu.md), girêdanên bişkojkan, paletên rengan -- bi `--config` nayên guhertin: ew li `~/.config/navigator` dimînin.

## Reng û tîp

| Vebijark | Çi dike |
|---|---|
| `--theme NAME` | Şemayeke rengan a din bi kar tîne |
| `--list-themes` | Navên şemayên rengan çap dike, û derdikeve |
| `--palette dos` | Her rengî wekî ku karta VGA ya DOS Navigator nîşan dida nîşan dide, çi şemaya rengan a termînalê be jî |
| `--palette terminal` | Şanzdeh rengan ji şemaya rengan a termînalê re dihêle |
| `--reprogram-palette` | Heta ku Navigator dixebite şanzdeh rengên termînalê li yên DOS saz dike, ji bo termînalê ku bi rêyeke din nayê rengdan |
| `--colors DEPTH` | Termînal çend rengan nîşan dide: `mono`, `8`, `16`, `256` an `truecolor`. `auto` li gorî `$COLORTERM` û `$TERM` diçe |
| `--glyphs SET` | Fontê termînalê kîjan tîpan xêz dike: `ascii` çarçoveyan bi `+` û `-` xêz dike, `unicode` qutiyan xêz dike, `nerd` ji bo Nerd Font li kêleka her navê pelê îkonekê zêde dike. `auto` texmîn dike |
| `--marks LOOK` | Qutiyên nîşankirinê û bişkojkên radyoyê çawa xuya dikin: `dos` `[X]` û `(•)` ye, `brackets` `[✓]` û `(●)` ye, `boxes` bêyî kevan e |
| `--charset NAME` | Komeya tîpan a termînalê ku ne UTF-8 e, mîna `koi8-r`, `cp866` an `iso8859-2`. Bêyî wê ya localê tê bikaranîn |
| `--graphics HOW` | Nîşander wêneyekî çawa xêz dike: `kitty`, `sixel`, an `none` ji bo nîşandana baytên wî. Bêyî wê termînal tê pirsîn |
| `--no-dim-modal` | Tiştê li pişt qutiya diyalogê bi rengê xwe yê tevahî dihêle, ne kêmreng; `--dim-modal` dîsa vedike |

[Bişkojk û reng](customizing.md#reng) derbarê temayan de bêtir dibêje.

## Ziman û alî

| Vebijark | Çi dike |
|---|---|
| `--language CODE` | Zimanê sernav û peyaman, mîna `lv`, `ru`, `ja` an `en`. Bêyî wê *Ziman* a mîhengan tê bikaranîn, wekî din `$LANG` |
| `--direction auto` | Gava ziman ji rastê ber bi çepê tê nivîsandin, mîna îbranî an erebî, dîmenderê neynik dike. Bêyî vebijarkê *Alîyê nivîsê* a mîhengan tê bikaranîn, ku bi vê dest pê dike |
| `--direction rtl` | Dîmenderê çi ziman be jî neynik dike, da ku ji rastê ber bi çepê bê xwendin |
| `--direction ltr` | Dîmenderê tu car neynik nake |
| `--bidi app` | Navigator nivîsa ji rastê ber bi çepê berî şandinê bi xwe rêz dike. Bêyî vebijarkê termînal tê nasîn û rêya rast tê hilbijartin |
| `--bidi words` | Her peyva ji rastê ber bi çepê berepaş tê şandin, ji bo termînalekî mîna kitty ku dîsa wê vedigerîne |

Heman hilbijartin li ser rûpela [Navrû](settings.md#navrû) a mîhengan in.

## Gava tiştek xelet diçe

| Vebijark | Çi dike |
|---|---|
| `--on-error dialog` | Çewtiyeke nediyar qutiyekê bi hûrgiliyên xwe nîşan dide, û hûn dikarin berdewam bikin |
| `--on-error crash` | Çewtiyeke nediyar Navigator diqedîne û hûrgiliyên xwe çap dike |

Bi her awayî çewtî li `errors.log` tê zêdekirin, li kêleka danegehê: di `~/.local/state/navigator` de, an di peldanka ku `--database` bi nav dike de. Rûpela [Pergal](settings.md#pergal) a mîhengan heman hilbijartinê heye.

## Di hundirê Navigator de

Nivîsandina `nav` li ser rêza fermanê ya Navigator bi xwe kopiyeke duyem dest pê nake: dibêje ku Navigator jixwe dixebite û `Ctrl+O` vedigere wî.
