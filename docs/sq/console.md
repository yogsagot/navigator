# Rreshti i komandave dhe konsola

Nën panelet është një rresht komandash, dhe pas dritareve një konsolë: një terminal në të cilin punon guaska juaj.

## Rreshti i komandave

Çfarë shkruani sa kohë tastiera është te një panel shkon te rreshti i komandave. `Enter` e ekzekuton në guaskë, në
dosjen e panelit aktiv, dhe dalja shfaqet në konsolë.

![Rreshti i komandave me 'cat s' të shkruar dhe lista e dy emrave që e plotësojnë](shots/completion.svg)

| Tasti | Çfarë bën |
|---|---|
| `Enter` | Ekzekuton komandën |
| `Ctrl+Enter` | Vendos në rresht emrin e skedarit nën kursor |
| `Ctrl+E`, `Ctrl+X` | Thërret komandën e mëparshme dhe të tjetrën |
| `Tab` | Plotëson fjalën që po shkruhet, kur rreshti ka tekst |
| `Esc` | Pastron rreshtin |

Sa kohë rreshti ka tekst, `Left`, `Right`, `Home` dhe `End` e redaktojnë atë. `Enter` mbi një program në panel e ekzekuton.

Pas një komande panelet i lexojnë përsëri dosjet e tyre, dhe paneli aktiv ndjek guaskën nëse komanda ndryshoi dosjen.

## Konsola

`Ctrl+O` i fsheh dritaret dhe shfaq konsolën; `Ctrl+O` përsëri i kthen. Sa kohë dritaret janë të fshehura,
tastet shkojnë te guaska, ose te programi që ekzekutohet në të.

![Konsola: dy komanda të shkruara te kërkesa e guaskës, ls -l dhe git status --short, me daljen e tyre, dhe rreshti i komandave poshtë](shots/console.svg)

`Shift+PgUp` dhe `Shift+PgDn` lëvizin mbrapsht nëpër atë që ka shfaqur konsola, dhe `Shift+Up` dhe `Shift+Down`
lëvizin nga një rresht.

Sa kohë një program ekzekutohet në konsolë, ai merr çdo tast, përfshirë `F1` dhe `F10`; dilni më parë nga programi
në mënyrën e tij.

## Një komandë në një dritare

Një komandë mund të ekzekutohet në një dritare më vete, pranë paneleve, në vend të konsolës. Filloni rreshtin e komandave
me `&`, ose shtypni `Shift+Enter` në vend të `Enter`.

![Një guaskë e largët në një dritare me titull ssh backup@files.example.org: përshëndetja e serverit dhe një komandë df me daljen e saj](shots/command-window.svg)

Programi në dritare merr çdo tast, përveç atyre që sjellin përpara një dritare tjetër. Kur përfundon, dritarja
e mban daljen dhe titulli i saj thotë si përfundoi; `Esc` ose `Enter` e mbyll. Mbyllja e dritares ndërsa
programi ekzekutohet e ndërpret programin.

*Mjetet > Guaskë e largët* hap në një dritare të tillë një guaskë në një server, në një kontejner ose në një pajisje.

## Ekzekutimi i një komande

*Skedari > Ekzekuto komandë sistemi* kërkon një komandë në një rresht që ndan historikun me rreshtin e komandave.

- *Në një dritare* e ekzekuton në një dritare më vete, jo në konsolë.
- *E zmadhuar* e hap atë dritare mbi gjithë desktopin.
- *Modale* e mban tastierën në atë dritare derisa të mbyllet.

## Historiku i komandave

`Alt+F8`, ose *Mjetet > Historiku i komandave*, liston komandat që keni shkruar, më e reja e fundit.

![Kutia Historiku i komandave: gjashtë komanda, e para e shënuar si e mbajtur, dhe butonat Ekzekuto, Hiq, Redakto, Vrit dhe Anulo](shots/command-history.svg)

- *Ekzekuto*, ose `Enter`, ekzekuton komandën nën kursor.
- *Hiq* e vendos në rreshtin e komandave pa e ekzekutuar.
- *Redakto* e ndryshon në një kuti; komanda e ndryshuar bëhet më e reja.
- *Vrit*, ose `Del`, e heq nga historiku.

Shkrimi mbi listë shkon te rreshti *Filtri* mbi të, dhe lista shfaq vetëm komandat që përmbajnë tekstin, në çdo gjendje shkronjash; `Esc` e pastron, dhe *X* pranë tij po ashtu.

*Mjetet > Kërkim i paqartë në historik*, `Alt+Shift+F8`, kërkon komandat e shkruara këtu dhe në guaskë me `fzf`.

## Historikët e skedarëve

`Alt+PgDn` liston skedarët e shikuar më parë dhe `Alt+PgUp` skedarët e redaktuar më parë; ata janë *Historiku i shikimit* dhe
*Historiku i redaktimit* në menynë *Mjetet*. *Hap* e hap përsëri skedarin nën kursor, dhe *Fshi hyrjen*
e heq nga lista.
