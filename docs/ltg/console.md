# Komandrinda i konsule

Zam paneļim ir komandrinda, a aiz lūgim ir konsule: termināls, kurā struodoj tovs čaula.

## Komandrinda

Kū tu raksti, kamār tausteņs ir panelim, nūkļaun komandrindā. `Enter` izpylda tū čaulā, aktivuo
paneļa direktorejā, i izvade ruodās konsulē.

![Komandrinda ar nūraksteitu cat s i divu vuordu saroksts, kas tū papyldyna](shots/completion.svg)

| Tausteņs | Kū tys dora |
|---|---|
| `Enter` | Izpylda komandu |
| `Ctrl+Enter` | Īlik rindā faila vuordu zam kursora |
| `Ctrl+E`, `Ctrl+X` | Atsauc īprīkšejū i nuokamū komandu |
| `Tab` | Papyldyna rakstamū vuordu, ka rindā ir teksts |
| `Esc` | Nūteira rindu |

Kamār rindā ir teksts, `Left`, `Right`, `Home` i `End` tū lobuoj. `Enter` iz programys panelī tū palaiž.

Piec komandys paneli puorlasa sovys direktorejis, i aktivais paneļs sekoj čaulai, ka komanda ir puormainejuse
direktoreju.

## Konsule

`Ctrl+O` paslāpj lūgus i ruoda konsuli; vēļreiz `Ctrl+O` atgrīž tūs. Kamār lūgi ir paslāptī,
tausteni īt čaulai voi programai, kas tymā struodoj.

![Konsule: divys komandys čaulys uzaicynuojumā, ls -l i git status --short, ar juo izvadi, i komandrinda apakšā](shots/console.svg)

`Shift+PgUp` i `Shift+PgDn` ritynoj atpakaļ pa tū, kū konsule ir ruodejuse, a `Shift+Up` i `Shift+Down`
ritynoj pa vīnai rindai.

Kamār konsulē struodoj programa, tei sajam vysus taustenus, tai skaitā `F1` i `F10`; pyrma tuo izej nu programys
juos pošys veidā.

## Komanda lūgā

Komandu var palaist sovā lūgā blakus paneļim, na konsulē. Suoc komandrindu ar `&` voi nūspīd `Shift+Enter`
`Enter` vītā.

![Attuoluo čaula lūgā ar nūsaukumu ssh backup@files.example.org: servera apsveicynuojums i df komanda ar juos izvadi](shots/command-window.svg)

Programa lūgā sajam vysus taustenus, kuri naizvalk iz prīšku cytu lūgu. Kod tei beidzās, lūgs
patur izvadi, i juo nūsaukums pasaka, kai tys beidzās; `Esc` voi `Enter` tū aiztaisa. Ka lūgu aiztaisa, kamār
programa struodoj, programa teik beigta.

*Reiki > Attuoluo čaula* attaisa čaulu serverī, konteinerī voi īreicī tai lūgā.

## Izpyldeit komandu

*Fails > Izpyldeit OS komandu* vaicoj komandu rindā, kas daloj komandrindys viesturi.

- *Lūgā* izpylda tū sovā lūgā, na konsulē.
- *Palelynuots* attaisa tū lūgu pa vysu dorbavērsmi.
- *Modals* patur tausteņu tymā lūgā, kamār tys nateik aiztaiseits.

## Komandu viesture

`Alt+F8` voi *Reiki > Komandu viesture* ruoda komandys, kuras tu esi rakstejs, nūjaunuokuo pādejā.

![Komandu viestures lūgs: sešys komandys, pyrmuo atzeimāta kai paturama, i pogys Palaist, Īlikt, Lobuot, Dzēst i Atceļt](shots/command-history.svg)

- *Palaist* voi `Enter` izpylda komandu zam kursora.
- *Īlikt* īlik tū komandrindā, tū naizpyldūt.
- *Lobuot* maina tū lūgā; maineitā komanda kļyust par nūjaunuoko.
- *Dzēst* voi `Del` nūjam tū nu viestures.

Raksteišona sarokstā īt iz augšejū rindu *Filtrs*, i saroksts ruoda viņ tuos komandys, kuruos ir teksts, jebkurā
reģistrā; `Esc` tū nūteira, tai pat dora *X* blakus.

*Reiki > Viesturis meklēšona ar fzf*, `Alt+Shift+F8`, meklej komandys, kuras raksteitys tī i čaulā, ar `fzf`.

## Failu viesturis

`Alt+PgDn` ruoda agruok skateitūs failus i `Alt+PgUp` agruok lobuotūs failus; tys ir *Failu skateišonys viesture*
i *Failu lobuošonys viesture* izvieļnī *Reiki*. *Attaiseit* attaisa failu zam kursora vēļreiz, a *Dzēst īrokstu*
nūjam tū nu saroksta.
