# Git

Dodatak git donosi git u Navigator: stanje svake datoteke i granu na pločama te PyCharmove git alate -- povijest
repozitorija s njegovim granama, prozor za pripremu i commitanje promjena te okvir s granama. Radi s repozitorijem u
kojem je aktivna ploča i sam pokreće naredbu `git`, pa mu treba samo instalirani git.

| Naredba | Tipka | Što otvara |
|---|---|---|
| `Alati > Dodaci > Git > Povijest` | `Ctrl+Shift+G` | [Povijest](#povijest) |
| `Alati > Dodaci > Git > Commit...` | `Alt+Shift+G` | [Prozor Commit](#prozor-commit) |
| `Alati > Dodaci > Git > Grane...` | `Ctrl+Shift+B` | [Grane](#grane) |

Tipka koju već koristi drugi dodatak ili vaši vlastiti prečaci ostaje slobodna;
`Mogućnosti > Konfiguracija > Prečaci tipkovnice` navodi tipke prozora pod *Git povijest* i *Git commit*. Izvan
repozitorija naredbe su sive, a izbornik kaže zašto. Izbornik desnog klika datoteke na ploči (pod *Dodaci*) sadrži
*Git: povijest ove datoteke*, koji otvara Povijest samo za tu datoteku.

## Povijest

Grane su lijevo: *Sve grane*, trenutačno aktivna (*HEAD*), lokalne, udaljene po udaljenom repozitoriju te oznake.
`Enter` na grani prikazuje njezinu povijest.

Commitovi su desno, najnoviji prvi, svaki s grafom commitova, granama i oznakama koje pokazuju na njega, naslovom,
autorom, datumom i kratkim hashom. Upisano ide u redak *Filtar* iznad njih, koji zadržava commitove čiji naslov, autor
ili hash sadrži svaku upisanu riječ. Povijest čita onoliko commitova koliko kaže `Mogućnosti > Postavke > Git` (u početku
1000).

Ispod commitova nalazi se commit pod pokazivačem (njegov hash, autor, datum i cijela poruka) i datoteke koje je
promijenio. `Enter` ili `F3` na datoteci prikazuje je uz njezinu verziju prije commita.

| Tipka | Što radi |
|---|---|
| `Tab`, `Shift+Tab` | Prelazak između grana, commitova i datoteka |
| `Enter` | Na grani prikazuje njezinu povijest; na commitu prelazi na njegove datoteke; na datoteci prikazuje njezine promjene |
| `F3` | Datoteka pod pokazivačem uz njezinu verziju prije commita |
| `Ctrl+A` | Povijest svih grana |
| `Ctrl+R` | Ponovno čitanje repozitorija |
| `Esc` | Zatvaranje prozora |

## Prozor Commit

Promjene u radnom stablu, pod *Sukobi*, *Pripremljeno*, *Promjene* i *Nepraćeno*, svaka datoteka sa slovom koje joj daju
ploče: `M` izmijenjena, `A` dodana, `D` izbrisana, `R` preimenovana, `?` nepraćena, `U` u sukobu. Datoteka promijenjena i
u pripremljenom i nakon toga navedena je dvaput.

| Tipka | Što radi |
|---|---|
| `Space`, `Ins` | Priprema datoteku pod pokazivačem ili je uklanja iz pripreme ako je pripremljena; na naslovu skupine cijelu skupinu. Priprema datoteke u sukobu označava je riješenom |
| `Gray +`, `Gray -` | Priprema svih promjena, uklanjanje svega iz pripreme |
| `Enter`, `F3` | Datoteka uz njezinu drugu verziju: pripremljena datoteka uz onu iz HEAD-a, ostale uz pripremljenu |
| `F4` | Uređivanje datoteke |
| `Ctrl+Enter` | Commit |
| `Ctrl+R` | Ponovno čitanje radnog stabla |

Napišite poruku u retku *Poruka* ili cijelu u Navigatorovu uređivaču gumbom *Poruka*: spremite je ondje i prozor će je
preuzeti. Označite *Ispravi* da biste promijenili posljednji commit umjesto stvaranja novog; prazna se poruka tada
popunjava porukom posljednjeg commita. *Commit* je siv dok ništa nije pripremljeno i dok nema poruke. *Vrati* nakon
pitanja poništava promjene datoteke pod pokazivačem (ili cijele skupine, na njezinu naslovu); datoteke koje git ne prati
ostaju netaknute.

Prozor ponovno čita radno stablo kad god Navigator spremi datoteku ili završi kopiranje, premještanje ili brisanje.

Drugi dodaci mogu u izbornik *Git* prozora dodati načine pisanja poruke: *Predloži poruku (Asistent)* dodatka assistant
piše poruku iz onoga što je pripremljeno.

## Grane

Okvir s granama: naslov mu je trenutačno aktivna grana, zatim *Nova grana*, *Prebaci na oznaku ili reviziju*, lokalne
grane i udaljene. Odabir grane otvara ono što se s njom može učiniti:

- *Prebaci* prelazi na nju. Udaljena grana preuzima se kao nova lokalna grana koja je prati.
- *Nova grana iz* stvara granu koja počinje ondje i prelazi na nju.
- *Spajanje u trenutnu* spaja je u trenutačno aktivnu granu. Kad se spajanje zaustavi na sukobima, okvir to javlja:
  riješite ih, pripremite datoteke u prozoru Commit i napravite commit.
- *Preimenuj* preimenuje lokalnu granu.
- *Izbriši* briše lokalnu granu nakon pitanja. Grana čiji commitovi nisu ni na jednoj drugoj grani briše se tek nakon
  drugog pitanja.

Kad git odbije (primjerice zbog promjena u radnom stablu koje bi prebacivanje prebrisalo), prikazuje se njegova vlastita
poruka. Nakon svake promjene ploče i otvoreni prozori dodatka ponovno čitaju repozitorij.

## Stanje na pločama

U git radnom stablu svaka datoteka i mapa koju ploča prikazuje završava slovom, u bojama stavki *VCS* iz
`Mogućnosti > Boje`:

| Slovo | Značenje |
|---|---|
| `M` | Izmijenjeno |
| `A` | Dodano (pripremljeno) |
| `D` | Izbrisano |
| `R` | Preimenovano ili kopirano |
| `?` | Nepraćeno |
| `!` | Zanemareno |
| `U` | Nespojeno: sukob koji treba riješiti |

Mapa dobiva najjače slovo od onoga što je promijenjeno ispod nje (`U`, zatim `M`, `D`, `R`, `A`, `?`); zanemarena
datoteka ne govori ništa o svojoj mapi. Naslov ploče navodi granu i koliko je ispred i iza svoje upstream grane
(`main ↑2↓1`; odvojeni HEAD prikazuje svoj commit), a opis alata naslova kaže isto riječima. Grana se povlači prije nego
što bi putanja bila skraćena toliko da se ne može pročitati.

Git se čita nakon svakog ispisa, u vlastitoj dretvi dodatka, pa spori `git status` nikad ne zadržava ploču. Kad je
uključeno *Automatski osvježi ploče* (`Mogućnosti > Upravitelj datoteka > Postavke`), `git add` ili `git commit`
napravljen izvan Navigatora vidi se odmah. Čita se samo lokalni disk, nikad arhiva ili popis *Traži:*.

## Postavke

`Mogućnosti > Postavke > Git`:

| Postavka | Što radi |
|---|---|
| *Commitova odjednom* | Koliko commitova Povijest čita |
| *Crtaj graf commitova* | Graf uz naslove |
| *Otvaraj povijest svih grana* | Povijest počinje poviješću svih grana, inače trenutačno aktivnom granom |
| *Stanje Gita* | Slovo svake datoteke i grana na pločama ([Stanje na pločama](#stanje-na-pločama)) |
