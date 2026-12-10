# Nisja e Navigator-it

Komanda është `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` dhe `RIGHT` janë dosjet ku hapen dy panelet. Me një të vetme, të dy panelet hapen aty; pa asnjë, të dy
hapen në dosjen aktuale. Secila mund të jetë adresë e një vendi tjetër nga disku, si
`sftp://user@host/dir` ose `trash:///`, ose një që shton një [shtojcë](plugins.md), si `ftp://host/`; shih
[Vende të tjera nga disku](drives.md).

Një opsion i dhënë në rreshtin e komandave vlen vetëm për atë seancë. Ai ka përparësi mbi
[cilësimet](settings.md) dhe nuk shkruhet kurrë prapa në to.

## Skedarët dhe vendet

| Opsioni | Çfarë bën |
|---|---|
| `-e FILE`, `--edit FILE` | Hap skedarin në [redaktues](editor.md) në fillim. Jepeni më shumë se një herë për më shumë skedarë. Një emër që nuk ekziston ende krijohet kur ruani |
| `--config PATH` | Lexon dhe ruan cilësimet në një skedar tjetër nga `~/.config/navigator/navigator.ini` |
| `--database PATH` | I mban historikët dhe faqerojtësit në një skedar tjetër nga `~/.local/state/navigator/navigator.db` |
| `--version` | Shtyp versionin dhe cila kopje e Navigator-it është instaluar, dhe del |

Skedarët që qëndrojnë pranë `navigator.ini` -- [menyja e përdoruesit dhe lidhjet e skedarëve](user-menu.md), tastet e
shkurtra, paletat -- nuk lëvizin me `--config`: ata mbeten në `~/.config/navigator`.

## Ngjyrat dhe shenjat

| Opsioni | Çfarë bën |
|---|---|
| `--theme NAME` | Përdor një skemë tjetër ngjyrash |
| `--list-themes` | Shtyp emrat e skemave të ngjyrave, dhe del |
| `--palette dos` | Shfaq çdo ngjyrë ashtu siç e shfaqte karta VGA e DOS Navigator-it, cilado qoftë skema e ngjyrave e vetë terminalit |
| `--palette terminal` | Ia lë gjashtëmbëdhjetë ngjyrat skemës së ngjyrave të vetë terminalit |
| `--reprogram-palette` | Cakton gjashtëmbëdhjetë ngjyrat e terminalit si ato të DOS-it ndërsa Navigator punon, për një terminal që nuk mund t'i marrë ngjyrat në asnjë mënyrë tjetër |
| `--colors DEPTH` | Sa ngjyra shfaq terminali: `mono`, `8`, `16`, `256` ose `truecolor`. `auto` shkon sipas `$COLORTERM` dhe `$TERM` |
| `--glyphs SET` | Cilat shenja vizaton shkronja e terminalit: `ascii` vizaton kornizat me `+` dhe `-`, `unicode` vizaton kuti, `nerd` shton një ikonë pranë çdo emri skedari për një shkronjë Nerd Font. `auto` hamendëson |
| `--marks LOOK` | Si duken kutitë e zgjedhjes dhe butonat radio: `dos` është `[X]` dhe `(•)`, `brackets` është `[✓]` dhe `(●)`, `boxes` nuk ka kllapa |
| `--charset NAME` | Bashkësia e shenjave e një terminali që nuk është UTF-8, si `koi8-r`, `cp866` ose `iso8859-2`. Pa të përdoret ajo e lokalizimit |
| `--graphics HOW` | Si e vizaton shikuesi një figurë: `kitty`, `sixel`, ose `none` për të shfaqur bajtet e saj. Pa të pyetet terminali |
| `--no-dim-modal` | E lë atë që është pas një kutie dialogu me ngjyrë të plotë, jo të zbehtë; `--dim-modal` e kthen përsëri |

[Tastet dhe ngjyrat](customizing.md#ngjyrat) ka më shumë për temat.

## Gjuha dhe drejtimi

| Opsioni | Çfarë bën |
|---|---|
| `--language CODE` | Gjuha e titujve dhe e mesazheve, si `lv`, `ru`, `ja` ose `en`. Pa të përdoret *Gjuha* e cilësimeve, përndryshe `$LANG` |
| `--direction auto` | E pasqyron ekranin kur gjuha shkruhet nga e djathta në të majtë, si hebraishtja ose arabishtja. Pa opsionin përdoret *Drejtim teksti* i cilësimeve, që fillon si ky |
| `--direction rtl` | E pasqyron ekranin cilado qoftë gjuha, që të lexohet nga e djathta në të majtë |
| `--direction ltr` | Nuk e pasqyron kurrë ekranin |
| `--bidi app` | Navigator-i e rendit vetë tekstin nga e djathta në të majtë para se ta dërgojë. Pa opsionin terminali njihet dhe zgjidhet mënyra e duhur |
| `--bidi words` | Çdo fjalë nga e djathta në të majtë dërgohet e kthyer mbrapsht, për një terminal si kitty që e kthen përsëri |

Të njëjtat zgjedhje ndodhen në faqen [Ndërfaqja](settings.md#ndërfaqja) të cilësimeve.

## Kur diçka shkon keq

| Opsioni | Çfarë bën |
|---|---|
| `--on-error dialog` | Një gabim i papritur shfaq një kuti me hollësitë e tij, dhe mund të vazhdoni |
| `--on-error crash` | Një gabim i papritur e mbyll Navigator-in dhe shtyp hollësitë e tij |

Në të dyja rastet gabimi shtohet te `errors.log`, pranë bazës së të dhënave: në `~/.local/state/navigator`, ose në
dosjen që emërton `--database`. Faqja [Sistemi](settings.md#sistemi) e cilësimeve ka të njëjtën zgjedhje.

## Brenda Navigator-it

Shtypja e `nav` në rreshtin e komandave të vetë Navigator-it nuk nis një kopje të dytë: thotë se Navigator-i po
ekzekutohet tashmë dhe se `Ctrl+O` kthen te ai.
