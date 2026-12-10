# Shikuesi

`F3` shfaq skedarin nën kursor pa e ndryshuar. Hapet menjëherë, sado i madh të jetë skedari.

![Shikuesi te një skedar Python, teksti i ngjyrosur, me vendin në skedar në kornizën e poshtme](shots/viewer.svg)

## Tastet

| Tasti | Çfarë bën |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Lëviz |
| `F2` | Thyen rreshtat e gjatë ose heq thyerjen |
| `F4` | Kalon mes tekstit, hex-it dhe dump-it |
| `F5` | Shkon te një adresë |
| `F6` | Ndryshon filtrin e shkronjave |
| `F7` | Kërkon; `Shift+F7` kërkon përsëri, `Ctrl+F7` mbrapsht |
| `Shift+F3` | Shfaq një skedar Markdown, HTML ose të ngjashëm të paraqitur si faqe, ose si burim |
| `Shift+F4` | Redakton skedarin |
| `Shift+F5` | Ruan skedarin me një emër tjetër |
| `Shift+F6` | Zgjedh kodimin me të cilin lexohet teksti |
| `Ctrl+T` | Ndjek fundin e një skedari që po rritet |
| `Ctrl+G` | Shfaq vetëm rreshtat që përputhen me një tekst |
| `Alt+PgDn` | Liston skedarët e shikuar më parë |
| `Esc`, `F3` | Mbyll shikuesin |

![I njëjti skedar në modalitetin hex: zhvendosja, bajtet dhe shkronjat që ato paraqesin](shots/viewer-hex.svg)

Të njëjtat komanda ndodhen në menynë *Shiko*, që është në shiritin e menysë sa kohë ka një shikues të hapur.

Në modalitetin hex mund t'i ndryshoni bajtet: shtypni shifra hex mbi to, ose shtypni `Tab` dhe shkruani shkronja.
`Shift+F2` i shkruan ndryshimet në skedar.

## Hapja e një skedari

| Tasti ose zëri | Çfarë bën |
|---|---|
| `F3`, *Skedari > Shiko > Si është* | Shfaq skedarin nën kursor në mënyrën që i ka vendin më të mirë llojit të tij, shih më poshtë |
| `Alt+F3`, *Skedari > Shiko > Pamje alternative* | E shfaq në shikuesin e Navigator-it, kurrë si tabelë, si arkiv ose me programin e `viewers.ini` |
| *Skedari > Shiko > Si tekst*, *Si hex* | Hap shikuesin në modalitetin tekst ose hex |
| *Skedari > Shiko > Si bazë të dhënash* | Hap një skedar dBase ose SQLite si [tabelë](#tabelat), cilido qoftë emri i tij |
| *Skedari > Shiko > Si fletë llogaritëse* | Hap një skedar CSV ose TSV si tabelë |
| *Skedari > Shiko > Hap* | Shfaq një skedar që zgjidhni në një [kuti skedarësh](dialogs.md#zgjedhja-e-një-skedari), pa qenë nevoja për menaxherin e skedarëve |
| `Alt+PgDn` | Shfaq një skedar nga lista e skedarëve të shikuar më parë |

`F3` e hap një skedar dBase, SQLite ose CSV si tabelë dhe hyn brenda një arkivi, si `Enter`. Përndryshe, kur
`viewers.ini` përmend një program për skedarin, ai program e shfaq ([lidhjet e skedarëve](user-menu.md#lidhjet-e-skedarëve));
përndryshe e shfaq shikuesi i Navigator-it. Kur *Shikuesi i brendshëm* nuk është i shënuar në faqen [Sistemi](settings.md#sistemi) të
cilësimeve, `F3` ekzekuton programin e `viewers.ini`, përndryshe `$PAGER`.

`F3` mbi një dosje llogarit madhësinë e gjithçkaje brenda saj.

## Çfarë shfaq në mënyrë të veçantë

Disa skedarë shfaqen si diçka tjetër dhe jo si teksti i tyre. `Shift+F3`, ose *Shiko > Pamja e shënimit*, kalon mes
asaj pamjeje dhe tekstit të vetë skedarit; një shenjë në kornizën e poshtme, si `{Markdown}`, është e prerë me vijë
sa kohë shihni tekstin, dhe një klikim mbi të e kalon po ashtu.

![Një skedar Markdown i shfaqur si faqe: një titull i nënvizuar, një paragraf, një listë me pika dhe një tabelë, dhe {Markdown} në kornizën e poshtme](shots/markup-view.svg)

- **Markdown dhe HTML** shfaqen si faqe: titujt, listat, tabelat, citimet dhe blloqet e kodit të
  paraqitura, dhe paragrafët të shtruar sipas gjerësisë së dritares. Terminali juaj mund ta hapë një lidhje në faqe.
  Kërkimi me `F7` kërkon në tekstin e vetë skedarit dhe e tregon vendin në faqe.
- Me [shtojcën](plugins.md) *documents*, edhe **skedarët reStructuredText, EPUB, Word dhe OpenDocument** shfaqen si faqe, dhe
  **një PDF** si teksti i tij, faqe pas faqeje: figurat në të lihen jashtë, dhe `F7` nuk e gjen tekstin e një
  PDF-je, sepse ai është i paketuar brenda skedarit.
- **Arti ANSI** (`.ans`) vizatohet me ngjyrat e veta, ashtu si e vizatonte një ekran DOS ose një BBS: blloqet dhe
  vijat e faqes së kodit 437, gjashtëmbëdhjetë ngjyrat VGA dhe lëvizjet e kursorit. `Shift+F3` shfaq në vend të kësaj
  kodet e tij të kontrollit.
- **Një figurë** vizatohet si figurë në një terminal që mund ta vizatojë, përmes protokollit grafik të kitty-t ose
  sixel. Shumica e llojeve të figurave kërkojnë paketën Python Pillow (`pip install navigator-fm[images]`);
  pa të vizatohet vetëm një PNG në kitty. Gjetkë shfaqen bajtet e figurës. `--graphics` te
  [rreshti i komandave](command-line.md#ngjyrat-dhe-shenjat) tregon çfarë mund të bëjë terminali kur pyetja ndaj tij dështon.
- **JSON, YAML, TOML, XML dhe listat e veçorive** hapen si tekst, dhe `Shift+F3` i shfaq si [pemë të
  dhënash](#pema-e-të-dhënave).
- **Skedarët dBase, SQLite dhe CSV** hapen si [tabelë](#tabelat) regjistrimesh në një dritare më vete.

Një skedar më i madh se 4 MB, ose një figurë më e madhe se 64 MB, shfaqet si tekst. Cilësimet
[Llojet e shikuesit](settings.md#llojet-e-shikuesit) tregojnë cilat lloje shfaqen në mënyrë të veçantë dhe me cilat maska skedarësh.

## Shikimi i shpejtë

`Ctrl+Q` shfaq skedarin nën kursor në vendin e panelit tjetër dhe ndjek kursorin kur ai lëviz. `Tab`
e kalon tastierën në pamje, ku funksionojnë tastet e shikuesit.

![Shikimi i shpejtë në vendin e panelit të djathtë: teksti i skedarit LICENSE nën kursorin e panelit të majtë](shots/quick-view.svg)

## Kërkimi

`F7` kërkon në skedar. `Shift+F7` kërkon përsëri dhe `Ctrl+F7` kërkon mbrapsht.

![Kutia e kërkimit e shikuesit: teksti, i njëjti tekst si bajte hex, opsionet dhe drejtimi](shots/viewer-find.svg)

- *Kërko* është teksti që kërkohet. *Hex* është i njëjti kërkim i shkruar si bajte me shifra hex; shkruani në
  rreshtin që i përshtatet më mirë asaj që kërkoni.
- *Dallo shkronjat* i dallon shkronjat e mëdha nga të vogla.
- *Fjalë të plota* kalon tekstin kur ai është pjesë e një fjale më të gjatë.
- *Drejtimi*: *Përpara* drejt fundit të skedarit, ose *Mbrapa* drejt fillimit të tij.

Kërkimi në një skedar të madh tregon përparimin e tij, dhe *Ndal*, `Esc` ose `Enter` e përfundon.

## Shko te një adresë

`F5` në modalitetin hex kërkon një *Adresa*, një pozicion në skedar të shkruar në hex, dhe e shfaq skedarin që andej.

## Filtrimi i rreshtave

`Ctrl+G`, ose *Shiko > Filtro rreshtat*, shfaq vetëm rreshtat që përmbajnë një tekst.

![Kutia Filtro rreshtat: teksti error, dhe opsionet Shprehje e rregullt, Dallo shkronjat dhe Kthej](shots/filter-lines.svg)

- *Shprehje e rregullt* e merr tekstin si shprehje të rregullt.
- *Dallo shkronjat* i dallon shkronjat e mëdha nga të vogla.
- *Kthej (rreshtat që s'përputhen)* shfaq rreshtat që nuk e përmbajnë atë.

## Pema e të dhënave

`Shift+F3` mbi një skedar JSON, YAML, TOML, XML ose listë veçorish i shfaq të dhënat e tij si pemë, dhe `Shift+F3`
përsëri kthehet te teksti. Rreshti në fund është shtegu i nyjës nën kursor.

![Pema e të dhënave e një skedari JSON: çelësat dhe vlerat e tij, degët panels dhe servers të hapura, dhe .panels, shtegu i nyjës nën kursor, në fund](shots/data-tree.svg)

| Tasti | Çfarë bën |
|---|---|
| `F7` | Kërkon në çelësat dhe vlerat; `Shift+F7` kërkon përsëri |
| `Ctrl+S` | Gjen një çelës ndërsa e shkruani |
| `Ctrl+Ins` | Kopjon shtegun e nyjës në kujtesë |
| `Ctrl+Shift+C` | Kopjon vlerën e nyjës në kujtesë |
| `Shift+F4` | Redakton skedarin |
| `Esc` | Mbyll dritaren |

Menyja *Të dhënat* ka të njëjtat komanda, dhe *Zgjero të gjitha*.

## Kërkimi në një tabelë

`F7` në tabelë kërkon një tekst në regjistrimet. `Shift+F7` e përsërit kërkimin.

- *Kërko tekstin* është teksti që kërkohet.
- *Dallo shkronjat* i dallon shkronjat e mëdha nga të vogla.
- *Fusha*: *Në fushën e kursorit* kërkon vetëm në kolonën ku është kursori, *Të gjitha fushat* në çdo kolonë.
- *Drejtimi*: *Përpara* nga kursori drejt regjistrimit të fundit, *Mbrapa* drejt të parit, ose *E gjithë fusha*
  nga regjistrimi i parë e tutje.

## Tabelat

Një skedar dBase, SQLite ose CSV hapet si tabelë regjistrimesh.

![Një skedar CSV si tabelë: një rresht kreu me pesë kolona dhe tetë regjistrime, dhe 1/8 në kornizën e poshtme](shots/table-view.svg)

- `F2` tregon strukturën e tabelës: fushat e saj dhe llojet e tyre.
- `F3` mbi një fushë memo shfaq tekstin e memos në një kuti, ku funksionojnë tastet e shikuesit.
- `F6` mbi një skedar SQLite kërkon një pyetje. Ekzekutohet vetëm një pyetje që lexon; skedari nuk ndryshohet kurrë.
- `Shift+F6` mbi një skedar CSV ose TSV cakton si ndahet në qeliza: *Ndarësi* (*Presje*, *Pikëpresje*, *Tab*,
  *Pipe*, ose *Të tjera* me shenjën e shkruar pranë), nëse *Rreshti i parë është krye*, dhe
  *Kodimi*.
