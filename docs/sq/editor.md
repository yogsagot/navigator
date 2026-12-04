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

## Parapamje anësore

*Redaktuesi > Opsione > Parapamje anësore* (`Ctrl+Shift+P`, ose `‖` në kornizën e poshtme) tregon një skedar Markdown
ose HTML të paraqitur në të djathtë të tekstit të tij, siç e tregon [pamja e shënjimit](viewer.md#çfarë-shfaq-në-mënyrë-të-veçantë)
e `F3`, dhe e mban në hap me atë që shkruani. Ana e paraqitur ndjek tekstin: maja e saj është pjesa ku ndodhet rreshti
i parë i tekstit në ekran. Tërhiqni vijën midis të dyjave për ta bërë më të gjerë cilëndo anë; një klikim i dyfishtë i
ndan sërish në mënyrë të barabartë. Zëri është gri për skedarët e tjerë. Një skedar hapet sërish me ndarjen siç e
lini.

![Redaktuesi me një skedar Markdown: teksti në të majtë, të njëjtat shënime të paraqitura në të djathtë](shots/editor-preview.svg)

## Serverët e gjuhës

Një server gjuhe është një program që e kupton një gjuhë -- Python, C, Rust, Go, TypeScript e të tjera -- dhe thotë
çfarë nuk shkon me një tekst ndërsa po shkruhet. Kur *Redaktuesi > Opsione > Serveri i gjuhës* është i ndezur,
redaktuesi e hap tekstin te serveri për llojin e tij skedari, i dërgon atë që shkruani dhe nënvizon çfarë raporton
serveri. Kur *Numrat e rreshtave* është i ndezur, një shenjë pranë numrit tregon rreshtin: një gabim, një paralajmërim
ose një shënim.

Serveri i njeh edhe emrat në tekst: ku është përcaktuar secili, ku përdoret dhe çfarë është.

| Tasti | Çfarë bën |
|---|---|
| `Alt+Down` | Shkon te problemi tjetër, rrotull deri te i pari; mesazhi i tij shfaqet gjatë kalimit |
| `Alt+Up` | Shkon te ai para tij |
| `F12` | Shkon ku është përcaktuar emri nën kursor, duke hapur skedarin e tij nëse është tjetër -- në një projekt, në një skedë të dritares së projektit; disa vende ofrohen në një kuti |
| `Shift+F12` | Çdo vend ku përdoret emri nën kursor, në një kuti; zgjidhni një për të shkuar aty |
| `Ctrl+Alt+Left` | Kthehet ku është marrë `F12` ose referenca e fundit; sërish për atë para saj |
| `Ctrl+Shift+I` | Çfarë thotë serveri për emrin nën kursor -- tipin, dokumentimin -- pranë tij, deri te tasti tjetër |
| `Ctrl+Space` | Emrat që mund të vihen te kursori, në një kuti poshtë tij; shkrimi e ngushton listën, `Enter` vë emrin e zgjedhur në vend të emrit të nisur. Një i vetëm futet menjëherë |
| `Ctrl+Shift+Space` | Thirrja ku ndodhet kursori: parametrat e saj, ai që po shkruhet i veçuar |
| `Ctrl+Alt+L` | Rregullon tekstin siç e bën serveri: indentimet, boshllëqet, ndërprerjet e rreshtave. Me një bllok të shënuar, vetëm rreshtat e tij, nëse serveri mundet |
| `Shift+F6` | Riemërton emrin nën kursor: kërkon emrin e ri, pastaj e ndryshon kudo ku përdoret |
| `Alt+Enter` | Çfarë ofron serveri të bëhet këtu -- të ndreqet problemi nën kursor, të rregullohen importet -- në një kuti; zgjidhni një për ta bërë |

Ajo që ndryshojnë këto ndryshohet në redaktues, kurrë drejtpërdrejt në disk: një skedar që e prek ndryshimi dhe që nuk
është i hapur hapet në një dritare më vete, me tekstin e ndryshuar dhe të paruajtur, që ta shihni dhe ta ruani -- ose
ta zhbëni aty, një hap për çdo skedar. Një plotësim që kërkon një import e sjell edhe atë, në të njëjtin hap zhbërjeje.

Disa gjëra vijnë vetë ndërsa shkruani: pas një `.` hapet kutia e emrave, dhe pas një `(` parametrat e thirrjes shfaqen
pranë kursorit dhe ju ndjekin nga njëri te tjetri ndërsa shtypni presjet -- cilat karaktere e bëjnë këtë e zgjedh
serveri.

Të gjitha ndodhen te *Redaktuesi > Serveri i gjuhës* dhe, me një klikim të djathtë në tekst, te *Mjetet e serverit të
gjuhës*, me *Problemet...* (`Ctrl+Alt+P`), që liston çdo problem në një kuti për të zgjedhur një. Mbajtja e miut mbi një fjalë të nënvizuar shfaq edhe mesazhin e saj. `Ctrl+Shift+I` dhe
`Ctrl+Shift+Space` arrijnë te Navigator vetëm në një terminal që flet protokollin e tastierës kitty; gjetkë përdorni
menynë.

Opsioni është i fikur për një redaktues të ri; *Serveri i gjuhës* te *Opsione > Konfigurimi > Redaktues/Shikues* e
ndez për të gjithë. Cili server ekzekutohet për cilin skedar caktohet te `lsp.ini`, pranë `navigator.ini`, të cilin e
hap *Opsione > Redakto skedarin e serverëve të gjuhës*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Çdo seksion është një [maskë skedarësh](panels.md#maskat-e-skedarëve); i pari që përputhet me skedarin zgjedh serverin.
- `command` është komanda e serverit. E zbrazët, ose `none`, do të thotë asnjë server për ata skedarë.
- `language` është emri i gjuhës siç e njohin serverët.
- `roots` emëron skedarët ose dosjet që shënojnë dosjen e sipërme të një projekti, të kërkuara nga dosja e skedarit
  e lart. Një server niset një herë për çdo projekt dhe ndahet nga çdo skedar në të, dhe ndalet një minutë pasi
  mbyllet skedari i tij i fundit.

Skedari liston serverët e zakonshëm: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` dhe `jdtls`. Ata nuk janë pjesë e Navigator: instaloni ata që doni.
Ai që nuk është i instaluar thuhet një herë, kur një skedar e kërkon për herë të parë. Vetëm skedarët në disk hapen
te një server; një skedar në një disk të largët ose në një arkiv redaktohet si më parë.

## Projektet

![Një projekt: pema e dosjes së tij në të majtë, dy skedarë në skeda, dhe teksti i të dytit](shots/project.svg)

*Skedari > Projektet > Hap...* zgjedh një dosje nga një [pemë](trees.md#ndryshimi-i-dosjes) dhe e hap si projekt: një
dritare redaktuesi me skedarët e dosjes në një pemë në të majtë dhe një skedë për çdo skedar të hapur mbi tekst.
Dosja mund të jetë në disk ose kudo ku arrin një panel, si një server SFTP, një arkiv ose një kontejner; një skedar
nga një disk tjetër merret dhe kthehet kur e ruani, siç e bën `F4` aty.

| Tasti ose miu | Çfarë bën |
|---|---|
| `Enter` ose klikim i dyfishtë mbi një skedar në pemë | E hap në një skedë, ose e sjell përpara skedën e tij |
| `Enter` mbi një dosje, `+`, `-` | Hap ose mbyll degën |
| `Alt+F1` | Lëviz midis pemës dhe tekstit |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Skeda tjetër, ajo para saj |
| Një klikim mbi një skedë | Shfaq skedarin e saj |
| Një klikim mbi `×` të një skede | E mbyll; pyet fillimisht nëse teksti është ndryshuar |
| Tërheqja e një skede | E lëviz përgjatë shiritit |
| Një klikim i djathtë mbi një skedë | *Mbyll*, *Mbyll të gjitha*, *Mbyll të tjerat* |
| Tërheqja e vijës midis pemës dhe tekstit | E bën pemën më të gjerë ose më të ngushtë; klikimi i dyfishtë e kthen |
| `Ctrl+R`, `Ctrl+H` në pemë | Lexon sërish pemën; shfaq ose fsheh skedarët me pikë |

Çdo skedë mban kursorin, bllokun, shenjat dhe zhbërjen e vet, dhe `F2`, kërkimi dhe menyja *Redaktuesi* punojnë mbi
skedën e shfaqur. `Ctrl+F2` ruan çdo skedë të ndryshuar. Mbyllja e dritares pyet për çdo skedar të ndryshuar me radhë.

*Skedari > Projektet > Lista...* liston projektet e hapura më parë, më i riu i pari, siç e bën lista e skedarëve të
redaktuar më parë (`Space` e ngul një, `Delete` e harron). Një projekt hapet sërish siç e latë: skedat e tij, ajo e
shfaqur, vendi i çdo skedari, gjerësia e pemës dhe degët e saj të hapura. Pesë projektet e fundit të hapura listohen
edhe në fund të vetë menysë *Projektet*, të numëruara nga `1` deri në `5`.
