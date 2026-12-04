# Käsurida ja konsool

Paneelide all on käsurida ja akende taga konsool: terminal, milles töötab teie kest.

## Käsurida

Mis te tippite, kui paneelil on klaviatuur, läheb käsureale. `Enter` käivitab selle kestas, aktiivse paneeli
kataloogis, ja väljund ilmub konsooli.

![Käsurida, kuhu on tipitud „cat s“, ja kahe seda täiendava nime loend](shots/completion.svg)

| Klahv | Mida see teeb |
|---|---|
| `Enter` | Käivitab käsu |
| `Ctrl+Enter` | Paneb kursori all oleva faili nime reale |
| `Ctrl+E`, `Ctrl+X` | Kutsub tagasi eelmise ja järgmise käsu |
| `Tab` | Täiendab tippimisel olevat sõna, kui real on tekst |
| `Esc` | Tühjendab rea |

Kui real on tekst, muudavad seda `Left`, `Right`, `Home` ja `End`. `Enter` paneelis oleval programmil käivitab
selle.

Pärast käsku loevad paneelid oma kataloogid uuesti ja aktiivne paneel järgib kesta, kui käsk muutis kataloogi.

## Konsool

`Ctrl+O` peidab aknad ja näitab konsooli; uus `Ctrl+O` toob aknad tagasi. Kui aknad on peidetud, lähevad klahvid
kestale või selles töötavale programmile.

![Konsool: kaks kesta viiba juures tipitud käsku, ls -l ja git status --short, nende väljundiga, ning all käsurida](shots/console.svg)

`Shift+PgUp` ja `Shift+PgDn` kerivad tagasi läbi selle, mida konsool on näidanud, ning `Shift+Up` ja
`Shift+Down` kerivad rea kaupa.

Kui konsoolis töötab programm, saab see kõik klahvid, ka `F1` ja `F10`; väljuge programmist esmalt selle enda
viisil.

## Käsk aknas

Käsu saab käivitada konsooli asemel omaenda aknas paneelide kõrval. Alustage käsurida märgiga `&` või vajutage
`Enter`-i asemel `Shift+Enter`.

![Kaugkest aknas pealkirjaga ssh backup@files.example.org: serveri tervitus ja käsk df oma väljundiga](shots/command-window.svg)

Aknas olev programm saab kõik klahvid peale nende, mis toovad teise akna ette. Kui see lõpeb, jätab aken oma
väljundi alles ja pealkiri ütleb, kuidas see lõppes; `Esc` või `Enter` sulgeb selle. Akna sulgemine programmi
töötamise ajal lõpetab programmi.

*Tööriistad > Kaugkest* avab sellises aknas kesta serveris, konteineris või seadmes.

## OS-i käsu täitmine

*Fail > Täida OS-i käsk* küsib käsku real, mis jagab käsurea ajalugu.

- *Aknas* käivitab selle omaenda aknas, mitte konsoolis.
- *Suurendatud* avab selle akna üle kogu töölaua.
- *Modaalne* hoiab klaviatuuri selles aknas, kuni see suletakse.

## Käskude ajalugu

`Alt+F8` või *Tööriistad > Käskude ajalugu* loetleb teie tipitud käsud, uusim viimasena.

![Käskude ajaloo aken: kuus käsku, esimene märgitud säilitatavaks, ning nupud Käivita, Lisa, Muuda, Kustuta ja Loobu](shots/command-history.svg)

- *Käivita* või `Enter` käivitab kursori all oleva käsu.
- *Lisa* paneb selle käsureale seda käivitamata.
- *Muuda* muudab seda aknas; muudetud käsust saab uusim.
- *Kustuta* või `Del` eemaldab selle ajaloost.

Loendis tippimine läheb selle kohal olevale reale *Filter* ja loend näitab ainult käske, mis sisaldavad teksti,
suurtähtedest sõltumata; `Esc` tühjendab selle ja selle kõrval olev *X* samuti.

*Tööriistad > Hägune ajaloootsing*, `Alt+Shift+F8`, otsib siin ja kestas tipitud käskudest programmiga `fzf`.

## Failide ajalood

`Alt+PgDn` loetleb varem vaadatud ja `Alt+PgUp` varem muudetud failid; need on menüüs *Tööriistad* *Failide
vaatamise ajalugu* ja *Failide muutmise ajalugu*. *Ava* avab kursori all oleva faili uuesti ja *Kustuta kirje*
eemaldab selle loendist.
