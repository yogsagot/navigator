# Komandrinda un konsule

Zam paneļim ir komandrinda, a aiz lūgim ir konsule: termināls, kurā struoduoj tovs čaula.

## Komandrinda

Kū tu raksti, kamēr tausteņs ir panelim, nūkļaun komandrindā. `Enter` izpilda tū čaulā, aktivuo
paneļa direktorejā, un izvade rūdās konsulē.

![Komandrinda ar nūraksteitu cat s un divu vuordu saroksts, kas tū papyldyna](shots/completion.svg)

| Tausteņs | Kū tys dora |
|---|---|
| `Enter` | Izpilda komandu |
| `Ctrl+Enter` | Īliek rindā faila vuordu zam kursora |
| `Ctrl+E`, `Ctrl+X` | Atsauc ītuoju un nuokamū komandu |
| `Tab` | Papyldyna rakstamū vuordu, ka rindā ir teksts |
| `Esc` | Nūtira rindu |

Kamēr rindā ir teksts, `Left`, `Right`, `Home` un `End` tū lobuoj. `Enter` uz programys panelī tū palaiž.

Pēc komandys paneli puorlasa sovys direktorejis, un aktivais paneļs seko čaulai, ka komanda ir puormainejuse
direktoreju.

## Konsule

`Ctrl+O` paslāpj lūgus un ruoda konsuli; vēļreiz `Ctrl+O` atgrīž tūs. Kamēr lūgi ir paslāptī,
taustini īt čaulai voi programai, kas tymā struoduoj.

![Konsule: divys komandys čaulys uzaicynuojumā, ls -l un git status --short, ar juo izvadi, un komandrinda apakšā](shots/console.svg)

`Shift+PgUp` un `Shift+PgDn` ritynoj atpakaļ pa tū, kū konsule ir rōdejuse, a `Shift+Up` un `Shift+Down`
ritynoj pa vīnai rindai.

Kamēr konsulē struoduoj programa, tei sajam vysus taustinus, tai skaitā `F1` un `F10`; pyrma tuo izej nu programys
juos pošys veidā.

## Komanda lūgā

Komandu var palaist sovā lūgā blakus paneļim, na konsulē. Suoc komandrindu ar `&` voi nūspīd `Shift+Enter`
`Enter` vītā.

![Attuoluo čaula lūgā ar nūsaukumu ssh backup@files.example.org: servera apsveicynuojums un df komanda ar juos izvadi](shots/command-window.svg)

Programa lūgā sajam vysus taustinus, kuri naizvalk uz prīšku cytu lūgu. Kad tei beidzās, lūgs
patur izvadi, un juo nūsaukums pasaka, kai tys beidzās; `Esc` voi `Enter` tū slēdz. Ka lūgu aizver, kamēr
programa struoduoj, programa teik beigta.

*Reiki > Attuoluo čaula* attaisa čaulu serverī, konteinerī voi īreicī tai lūgā.

## Izpildeit komandu

*Fails > Izpildeit OS komandu* vaicoj komandu rindā, kas daloj komandrindys viesturi.

- *Lūgā* izpilda tū sovā lūgā, na konsulē.
- *Palelynuots* attaisa tū lūgu pa vysu dorbavērsmi.
- *Modals* patur tausteņu tymā lūgā, kamēr tys nateik aizvārts.

## Komandu viesture

`Alt+F8` voi *Reiki > Komandu viesture* ruoda komandys, kuras tu esi rakstejs, nūjaunuokuo pādejā.

![Komandu viestures lūgs: sešys komandys, pyrmuo atzeimāta kai paturama, un pogys Palaist, Īlikt, Lobuot, Dzēst un Atceļt](shots/command-history.svg)

- *Palaist* voi `Enter` izpilda komandu zam kursora.
- *Īlikt* īliek tū komandrindā, tū neizpildūt.
- *Lobuot* maina tū lūgā; maineitā komanda kļuust par nūjaunuoko.
- *Dzēst* voi `Del` nūjam tū nu viestures.

Raksteišona sarokstā īt iz augšejū rindu *Filtrs*, un saroksts ruoda viņ tuos komandys, kuruos ir teksts, jebkurā
reģistrā; `Esc` tū nūtira, tai pat dora *X* blakus.

*Reiki > Viesturis meklēšona ar fzf*, `Alt+Shift+F8`, meklej komandys, kuras raksteitys tī un čaulā, ar `fzf`.

## Failu viesturis

`Alt+PgDn` ruoda agrok skateitūs failus un `Alt+PgUp` agrok lobuotūs failus; tys ir *Failu skateišonys viesture*
un *Failu lobuošonys viesture* izvieļnī *Reiki*. *Attaiseit* attaisa failu zam kursora vēļreiz, a *Dzēst īrokstu*
nūjam tū nu saroksta.
