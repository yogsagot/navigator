# Git

Vtičnik git prinaša git v Navigator: stanje vsake datoteke in vejo na ploščah ter PyCharmova orodja za git --
zgodovino skladišča z njegovimi vejami, okno za pripravo in uveljavitev sprememb ter okence z vejami. Deluje na
skladišču, v katerem je aktivna plošča, in sam zaganja ukaz `git`, zato potrebuje le nameščen git.

| Ukaz | Tipka | Kaj odpre |
|---|---|---|
| `Orodja > Vtičniki > Git > Zgodovina` | `Ctrl+Shift+G` | [Zgodovina](#zgodovina) |
| `Orodja > Vtičniki > Git > Uveljavi...` | `Alt+Shift+G` | [Okno Uveljavi](#okno-uveljavi) |
| `Orodja > Vtičniki > Git > Veje...` | `Ctrl+Shift+B` | [Veje](#veje) |

Tipka, ki jo že uporablja drug vtičnik ali vaše lastne bližnjice tipkovnice, ostane prosta; `Možnosti > Konfiguracija >
Bližnjice tipkovnice` navaja tipke oken pod *Zgodovina Git* in *Uveljavitev Git*. Zunaj skladišča so ukazi sivi, meni
pa pove, zakaj. Kontekstni meni datoteke na plošči (pod *Vtičniki*) ima *Git: zgodovina te datoteke*, ki odpre
Zgodovino samo te datoteke.

## Zgodovina

Veje so na levi: *Vse veje*, izbrana veja (*HEAD*), krajevne veje, oddaljene veje po oddaljenih skladiščih in oznake.
`Enter` na veji pokaže njeno zgodovino.

Uveljavitve so na desni, najnovejše na vrhu, vsaka z grafom uveljavitev, vejami in oznakami pri njej, zadevo, avtorjem,
datumom in kratko zgoščeno vrednostjo. Tipkanje gre v vrstico *Filter* nad njimi, ki obdrži uveljavitve, katerih
zadeva, avtor ali zgoščena vrednost vsebuje vsako vtipkano besedo. Zgodovina prebere toliko uveljavitev, kot pove
`Možnosti > Nastavitve > Git` (sprva 1000).

Pod uveljavitvami sta uveljavitev pod kazalcem (njena zgoščena vrednost, avtor, datum in celotno sporočilo) ter
datoteke, ki jih je spremenila. `Enter` ali `F3` na datoteki jo pokaže ob njeni različici pred uveljavitvijo.

| Tipka | Kaj naredi |
|---|---|
| `Tab`, `Shift+Tab` | Premik med vejami, uveljavitvami in datotekami |
| `Enter` | Na veji pokaže njeno zgodovino; na uveljavitvi gre na njene datoteke; na datoteki pokaže njene spremembe |
| `F3` | Datoteka pod kazalcem ob njeni različici pred uveljavitvijo |
| `Ctrl+A` | Zgodovina vseh vej |
| `Ctrl+R` | Znova prebere skladišče |
| `Esc` | Zapre okno |

## Okno Uveljavi

Spremembe v delovnem drevesu, pod *Spori*, *Pripravljeno*, *Spremembe* in *Nesledeno*, vsaka datoteka s črko, ki ji
jo dajo plošče: `M` spremenjena, `A` dodana, `D` izbrisana, `R` preimenovana, `?` nesledena, `U` v sporu. Datoteka,
spremenjena tako v pripravljenem kot tudi po njem, je navedena dvakrat.

| Tipka | Kaj naredi |
|---|---|
| `Space`, `Ins` | Pripravi datoteko pod kazalcem ali jo odstrani iz priprave, če je pripravljena; na naslovu skupine vso skupino. Priprava datoteke v sporu jo označi kot razrešeno |
| `Gray +`, `Gray -` | Pripravi vse spremembe, odstrani vse iz priprave |
| `Enter`, `F3` | Datoteka ob njeni drugi različici: pripravljena ob tisti iz HEAD, druge ob pripravljeni |
| `F4` | Uredi datoteko |
| `Ctrl+Enter` | Uveljavi |
| `Ctrl+R` | Znova prebere delovno drevo |

Sporočilo napišite v vrstico *Sporočilo* ali celotno v Navigatorjevem urejevalniku s *Sporočilo...*: tam ga shranite in
okno ga prevzame nazaj. Označite *Popravi*, da spremenite zadnjo uveljavitev, namesto da naredite novo; prazno sporočilo
se tedaj zapolni s sporočilom zadnje uveljavitve. *Uveljavi* ostane siv, dokler ni ničesar pripravljenega ali ni sporočila.
*Razveljavi...* po vprašanju zavrže spremembe datoteke pod kazalcem (ali vse skupine, na njenem naslovu); datoteke, ki
jih git ne sledi, ostanejo nedotaknjene.

Okno znova prebere delovno drevo vsakič, ko Navigator shrani datoteko ali konča kopiranje, premikanje ali brisanje.

Drugi vtičniki lahko meniju *Git* okna dodajo načine za pisanje sporočila: *Predlagaj sporočilo (Pomočnik)...*
vtičnika assistant ga napiše iz pripravljenega.

## Veje

Okence z vejami: izbrana veja je njegov naslov, sledijo *Nova veja...*, *Preklopi na oznako ali revizijo...*, krajevne
veje in oddaljene. Izbira veje odpre, kaj je mogoče z njo narediti:

- *Preklopi* preklopi nanjo. Oddaljena veja se izbere kot nova krajevna veja, ki ji sledi.
- *Nova veja iz...* naredi vejo, ki se začne tam, in preklopi nanjo.
- *Spoji s trenutno* jo spoji z izbrano vejo. Ko se spajanje ustavi na sporih, to pove okence: razrešite jih, pripravite
  datoteke v oknu Uveljavi in uveljavite.
- *Preimenuj...* preimenuje krajevno vejo.
- *Izbriši* po vprašanju izbriše krajevno vejo. Vejo, katere uveljavitve niso na nobeni drugi veji, izbriše šele po
  drugem vprašanju.

Ko git zavrne (na primer zaradi sprememb v delovnem drevesu, ki bi jih preklop prepisal), se pokaže njegovo lastno
sporočilo. Po vsaki spremembi plošče in odprta okna vtičnika znova preberejo skladišče.

## Stanje na ploščah

V delovnem drevesu git se vsaka datoteka in mapa, ki jo navaja plošča, konča s črko v barvah vnosov *VCS* v
`Možnosti > Barve`:

| Črka | Pomen |
|---|---|
| `M` | Spremenjena |
| `A` | Dodana (pripravljena) |
| `D` | Izbrisana |
| `R` | Preimenovana ali kopirana |
| `?` | Nesledena |
| `!` | Prezrta |
| `U` | Nespojena: spor, ki ga je treba razrešiti |

Mapa dobi najmočnejšo črko tega, kar je pod njo spremenjeno (`U`, nato `M`, `D`, `R`, `A`, `?`); prezrta datoteka o
svoji mapi ne pove ničesar. Naslov plošče navaja vejo in koliko je pred svojo gorvodno vejo in za njo (`main ↑2↓1`;
ločeni HEAD pokaže svojo uveljavitev), namig naslova pa pove isto z besedami. Veja se umakne, preden bi bila pot
preveč skrajšana za branje.

Git se prebere po vsakem izpisu, v lastni niti vtičnika, zato počasen `git status` nikoli ne zadrži plošče. Ko je
vklopljeno *Samodejno osveži plošči* (`Možnosti > Upravitelj datotek > Nastavitev`), se `git add` ali `git commit`,
narejen zunaj Navigatorja, vidi takoj. Bere se le krajevni disk, nikoli arhiv ali izpis *Išči:*.

## Nastavitve

`Možnosti > Nastavitve > Git`:

| Nastavitev | Kaj naredi |
|---|---|
| *Št. uveljavitev naenkrat* | Koliko uveljavitev prebere Zgodovina |
| *Riši graf uveljavitev* | Graf ob zadevah |
| *Odpri zgodovino vseh vej* | Zgodovina se začne z zgodovino vseh vej, sicer z izbrano vejo |
| *Stanje Gita* | Črka vsake datoteke in veja na ploščah ([Stanje na ploščah](#stanje-na-ploščah)) |
