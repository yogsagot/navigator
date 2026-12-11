# Serverët e gjuhës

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
| `F12` | Shkon ku është përcaktuar emri nën kursor, duke hapur skedarin e tij nëse është tjetër -- në një projekt (shtojca *projects*), në një skedë të dritares së projektit; disa vende ofrohen në një kuti |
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

Opsioni është i fikur për një redaktues të ri; *Serveri i gjuhës* te *Opsione > Cilësimet > Serveri i gjuhës* e
ndez për të gjithë. Cili server ekzekutohet për cilin skedar caktohet te `lsp.ini`, pranë `navigator.ini`, të cilin e
hap *Opsione > Redakto skedarin e serverëve të gjuhës*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Çdo seksion është një [maskë skedarësh](../panels.md#maskat-e-skedarëve); i pari që përputhet me skedarin zgjedh serverin.
- `command` është komanda e serverit. E zbrazët, ose `none`, do të thotë asnjë server për ata skedarë.
- `language` është emri i gjuhës siç e njohin serverët.
- `roots` emëron skedarët ose dosjet që shënojnë dosjen e sipërme të një projekti, të kërkuara nga dosja e skedarit
  e lart. Një server niset një herë për çdo projekt dhe ndahet nga çdo skedar në të, dhe ndalet një minutë pasi
  mbyllet skedari i tij i fundit.

Skedari liston serverët e zakonshëm: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` dhe `jdtls`. Ata nuk janë pjesë e Navigator: instaloni ata që doni.
Ai që nuk është i instaluar thuhet një herë, kur një skedar e kërkon për herë të parë. Vetëm skedarët në disk hapen
te një server; një skedar në një disk të largët ose në një arkiv redaktohet si më parë.
