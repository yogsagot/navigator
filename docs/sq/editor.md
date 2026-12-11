# Redaktuesi

`F4` hap në redaktues skedarin nën kursor. Çdo komandë gjendet edhe në menynë *Redaktuesi*, që është në shiritin e
menysë sa kohë është i hapur një redaktues.

![Redaktuesi me një skedar Python: teksti i ngjyrosur, dhe rreshti, kolona, fundi i rreshtit dhe kodimi në kornizën e poshtme](shots/editor.svg)

## Tastet

| Tasti | Çfarë bën |
|---|---|
| `F2` | Ruan |
| `Shift+F2` | Ruan me emër tjetër |
| `Ctrl+F4` | Mbyll redaktuesin; pyet fillimisht nëse teksti është ndryshuar |
| `Alt+Backspace` | Zhbën |
| `Alt+Shift+Backspace` | Ribën |
| `Ctrl+Y` | Fshin rreshtin |
| `Ctrl+Backspace` | Fshin fjalën në të majtë |
| `Ctrl+N` | Fut një rresht |
| `F7`, `Ctrl+F7` | [Gjetja dhe zëvendësimi](#gjetja-dhe-zëvendësimi) |
| `Alt+G` | [Shkoni te një rresht](#shkoni-te-një-rresht) |
| `Alt+PgUp` | Liston skedarët e redaktuar më parë |

## Hapja e një skedari

| Tasti ose zëri | Çfarë hap |
|---|---|
| `F4` | Skedarin nën kursor |
| `Alt+F4`, `Ctrl+K`, *Skedari > Redakto > Redaktim alternativ* | Skedarin nën kursor në redaktuesin tjetër: shihni më poshtë |
| `Shift+F4`, *Skedari > Redakto > Redakto skedar të ri* | Një skedar që e emëroni në një [kuti skedari](dialogs.md#zgjedhja-e-një-skedari). Një emër që s'ekziston ende krijohet kur ruani |
| *Skedari > Redakto > Hap...* | Një skedar që e zgjidhni në një kuti skedari, pa qenë nevoja për menaxherin e skedarëve. Një emër që s'ekziston ende krijohet kur ruani |
| `Alt+PgUp` | Një skedar nga lista e skedarëve të redaktuar më parë |

`F4` përdor redaktuesin e Navigator, ndërsa *Redaktim alternativ* një program tjetër: atë që `editors.ini` emëron
për skedarin ([lidhjet e skedarëve](user-menu.md#lidhjet-e-skedarëve)), përndryshe një listë redaktuesish të instaluar
në terminal, si `vim` ose `nano`, ku ai që zgjidhni ekzekutohet në një dritare më vete. Kur *Redaktuesi i brendshëm*
është pa shenjë te faqja [Sistemi](settings.md#sistemi) e cilësimeve, dy tastet këmbejnë vendet: `F4` ekzekuton
programin e `editors.ini`, përndryshe `$EDITOR`, ndërsa *Redaktim alternativ* përdor redaktuesin e Navigator.
`Ctrl+K` është aty sepse shumë menaxherë dritaresh e mbyllin terminalin me `Alt+F4`.

`F4` mbi një dosje hap [atributet e skedarit](file-operations.md#atributet-e-skedarit) të saj.

Një skedar që është redaktuar më parë hapet aty ku e keni lënë.

## Blloqet dhe kujtesa

Mbani `Shift` ndërsa lëvizni kursorin, ose tërhiqni me miun, për të shënuar një bllok.

| Tasti | Çfarë bën |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Kopjon bllokun |
| `Shift+Del`, `Ctrl+X` | Pret bllokun |
| `Shift+Ins`, `Ctrl+V` | Ngjit |
| `Ctrl+Del` | Fshin bllokun |
| `Alt+Shift+I`, `Alt+Shift+O` | Zhvendos bllokun djathtas dhe majtas (indenton dhe çindenton) |
| `Alt+Shift+U`, `Alt+Shift+L` | Bën bllokun me shkronja të mëdha, të vogla |
| `Alt+T` | Rendit rreshtat e bllokut |
| `Alt+H` | Fsheh ose shfaq bllokun |

[Kopjimi dhe ngjitja](clipboard.md) shpjegon cilat nga tastet e kopjimit dhe të ngjitjes funksionojnë në cilin
terminal.

Nënmenyja *Opsione* ndërron sjelljen e kësaj dritareje, si indentimi automatik, numrat e rreshtave dhe ngjyrosja e
sintaksës. Çfarë ka një redaktues i ri në nisje caktohet te faqja [Redaktues/Shikues](settings.md#redaktuesshikues) e
cilësimeve.

## Gjetja dhe zëvendësimi

`F7` gjen tekst dhe `Ctrl+F7` e zëvendëson. `Shift+F7` përsërit kërkimin e fundit, bashkë me zëvendësimin.

Kutia hapet me një hamendje për atë që kërkoni: teksti i shënuar nëse është në një rresht, përndryshe fjala nën
kursor.

![Kutia Zëvendëso e redaktuesit: teksti për t'u gjetur, teksti i ri, opsionet, drejtimi, fusha dhe nisja](shots/editor-replace.svg)

- *Gjej tekstin* është teksti që kërkohet. `Down` në rresht hap historikun e kërkimeve të mëparshme.
- *Teksti i ri*, gjatë zëvendësimit, është ajo që vihet në vend të tij.

### Opsionet

- *Dallo madhësinë* dallon shkronjat e mëdha nga të voglat.
- *Vetëm fjalë të plota* kalon një përputhje që është pjesë e një fjale më të gjatë.
- *Pyet kur zëvendëson* pyet para çdo zëvendësimi: *Po*, *Jo*, *Të gjitha* për këtë dhe për çdo të mëvonshëm, ose *Anulo*.

### Ku të kërkohet

- *Drejtimi*: *Përpara* drejt fundit të tekstit, ose *Mbrapa* drejt fillimit të tij.
- *Fusha*: *Globale* kërkon në të gjithë tekstin, *Tekst i përzgjedhur* vetëm në bllokun e shënuar.
- *Nisja*: *E gjithë fusha* fillon nga fillimi i fushës, *Nga kursori* nga kursori.

### Zëvendësimi

*OK* zëvendëson përputhjen e parë. *Të gjitha* zëvendëson çdo përputhje dhe thotë sa u zëvendësuan. Çdo zëvendësim
mund të zhbëhet më vete.

### Shiriti i kërkimit

`Ctrl+F` dhe `Ctrl+R` hapin një shirit brenda dritares së redaktuesit në vend të një kutie. Ai gjen ndërsa shkruani,
ndriçon çdo përputhje në ekran dhe mund të kërkojë me shprehje të rregullta.

## Shkoni te një rresht

![Kutia Shko te rreshti me 120, numrin e shtypur së fundi, në rreshtin e saj](shots/go-to-line.svg)

`Alt+G` kërkon një numër rreshti dhe e çon kursorin në atë rresht. Rreshtat numërohen nga 1. Kutia hapet me numrin që
keni shtypur së fundi.

## Kufijtë

![Kutia Formato kufijtë: kufiri i majtë 0, kufiri i djathtë 72 dhe indentimi i paragrafit 4](shots/margins.svg)

*Redaktuesi > Paragrafi > Kufijtë* cakton tre numrat midis të cilëve punon formatimi i paragrafëve. Ata vlejnë vetëm
për këtë dritare redaktuesi; vlerat fillestare vijnë nga cilësimet e redaktuesit.

- *Kufiri i majtë* është kolona ku fillon çdo rresht.
- *Kufiri djathtas* është kolona e fundit që mund të arrijë një rresht.
- *Paragrafi* është kolona ku fillon rreshti i parë i një paragrafi.

Për të formatuar një paragraf, shënojeni si bllok dhe shtypni `Alt+J` për ta justifikuar, `Alt+L` për ta vënë kundrejt
kufirit të majtë, `Alt+R` kundrejt të djathtit, ose `Alt+C` për ta qendërzuar. I gjithë blloku trajtohet si një
paragraf i vetëm.

## Ngjyrosja e sintaksës

Redaktuesi dhe shikuesi ngjyrosin tekstin e një programi, të një faqeje web, të një skedari konfigurimi dhe të shumë
të tjerëve sipas asaj që është secila pjesë. Cila ngjyrosje i jepet një skedari vendoset nga emri i tij, te
`highlight.ini`, dhe për një skript pa mbaresë të njohur nga rreshti i tij i parë, si `#!/bin/sh`: *Opsione > Redakto
skedarin e theksimit* e hap atë skedar në redaktues.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Çdo seksion është një [maskë skedarësh](panels.md#maskat-e-skedarëve). Seksioni i parë që përputhet me skedarin dhe emëron
  një `lexer` zgjedh gjuhën; një skedar që s'e merr asnjë seksion i lihet Pygments ta hamendësojë.
- `lexer` emëron gjuhën, siç e emërton Pygments (`python3 -m pygments -L lexers` i liston). `none` nuk ngjyros asgjë;
  `auto` e lë Pygments të hamendësojë nga emri dhe përmbajtja.
- Një seksion mund të caktojë edhe opsionet e redaktuesit për ata skedarë, me emrat që kanë në seksionin `[editor]` të
  `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` dhe të tjera. Secili vjen nga seksioni i parë që përputhet dhe e cakton. Komentet e vetë skedarit i
  listojnë të gjitha. Një skedar i redaktuar më parë i mban opsionet me të cilat u la.

Për një dritare, *Redaktuesi > Lloji i skedarit* (`Ctrl+Shift+H`) zgjedh një gjuhë tjetër, dhe *Redaktuesi > Opsione >
Ngjyrosje sintakse* e fik dhe e ndez ngjyrosjen. Ngjyrat janë të temës.
