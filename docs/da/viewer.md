# Fremviseren

`F3` viser filen under markøren uden at ændre den. Den åbner med det samme, uanset hvor stor filen er.

![Fremviseren på en Python-fil, med farvelagt tekst og placeringen i filen på den nederste ramme](shots/viewer.svg)

## Taster

| Tast | Hvad den gør |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Ruller |
| `F2` | Ombryder lange linjer eller stopper ombrydningen |
| `F4` | Skifter mellem tekst, hex og dump |
| `F5` | Går til en adresse |
| `F6` | Ændrer tegnfilteret |
| `F7` | Søger; `Shift+F7` søger igen, `Ctrl+F7` baglæns |
| `Shift+F3` | Viser en Markdown-, HTML- eller lignende fil gengivet eller som kildetekst |
| `Shift+F4` | Redigerer filen |
| `Shift+F5` | Gemmer filen under et andet navn |
| `Shift+F6` | Vælger den kodning, teksten læses i |
| `Ctrl+T` | Følger enden af en fil, der vokser |
| `Ctrl+G` | Viser kun de linjer, der matcher en tekst |
| `Alt+PgDn` | Viser en liste over tidligere viste filer |
| `Esc`, `F3` | Lukker fremviseren |

![Den samme fil i hex-tilstand: forskydningen, bytene og de tegn, de svarer til](shots/viewer-hex.svg)

De samme kommandoer findes i menuen *Vis*, som står på menulinjen, mens en fremviser er åben.

I hex-tilstand kan du ændre bytes: skriv hex-cifre over dem, eller tryk på `Tab` og skriv tegn. `Shift+F2` skriver
ændringerne til filen.

## Åbning af en fil

| Tast eller menupunkt | Hvad den gør |
|---|---|
| `F3`, *Fil > Vis > Som den er* | Viser filen under markøren på den måde, der passer bedst til dens type, se nedenfor |
| `Alt+F3`, *Fil > Vis > Anden fremviser* | Viser den i Navigators fremviser, aldrig som tabel, arkiv eller med programmet fra `viewers.ini` |
| *Fil > Vis > Som tekst*, *Som hex* | Åbner fremviseren i tekst- eller hex-tilstand |
| *Fil > Vis > Som database* | Åbner en dBase- eller SQLite-fil som en [tabel](#tabeller), uanset navn |
| *Fil > Vis > Som regneark* | Åbner en CSV- eller TSV-fil som en tabel |
| *Fil > Vis > Åbn...* | Viser en fil, du vælger i en [filboks](dialogs.md#valg-af-en-fil), uden at filhåndteringen er nødvendig |
| `Alt+PgDn` | Viser en fil fra listen over tidligere viste filer |

`F3` åbner en dBase-, SQLite- eller CSV-fil som en tabel og går ind i et arkiv, som `Enter` gør. Ellers, når
`viewers.ini` angiver et program til filen, viser det program den ([filtilknytninger](user-menu.md#filtilknytninger));
ellers gør Navigators fremviser det. Hvis *Intern fremviser* er fravalgt på siden [System](settings.md#system) i
indstillingerne, kører `F3` programmet fra `viewers.ini`, ellers `$PAGER`.

`F3` på en mappe tæller størrelsen af alt i den.

## Hvad der vises på en særlig måde

Nogle filer vises som noget andet end deres tekst. `Shift+F3` eller *Vis > Gengivet visning* skifter mellem
det og filens egen tekst; et mærke på den nederste ramme, såsom `{Markdown}`, er streget over, mens du ser
teksten, og et klik på det skifter også.

![En Markdown-fil vist som en side: en understreget overskrift, et afsnit, en liste med punkttegn og en tabel, og {Markdown} på den nederste ramme](shots/markup-view.svg)

- **Markdown og HTML** vises som en side: overskrifter, lister, tabeller, citater og kodeblokke
  er sat op, og afsnit er brudt om til vinduets bredde. Din terminal kan åbne et link på siden.
  Søgning med `F7` søger i filens egen tekst og viser stedet på siden.
- Med [udvidelsen](plugins.md) *documents* vises også **reStructuredText-, EPUB-, Word- og OpenDocument-filer** som en side, og **en
  PDF** som sin tekst, side for side: billeder i den udelades, og `F7` finder ikke teksten i en PDF, fordi den er
  pakket inde i filen.
- **ANSI-kunst** (`.ans`) males i sine egne farver, som en DOS-skærm eller en BBS tegnede den: dens blokke og streger
  fra tegntabel 437, dens seksten VGA-farver og dens markørbevægelser. `Shift+F3` viser i stedet dens escape-koder.
- **Et billede** tegnes som et billede på en terminal, der kan tegne et, gennem kittys grafikprotokol eller
  sixel. De fleste billedtyper kræver Python-pakken Pillow (`pip install navigator-fm[images]`);
  uden den tegnes kun en PNG på kitty. Andre steder vises billedets bytes. `--graphics` på
  [kommandolinjen](command-line.md#farver-og-tegn) angiver, hvad terminalen kan, når det går galt at spørge den.
- **JSON, YAML, TOML, XML og property lists** åbner som tekst, og `Shift+F3` viser dem som et [datatræ](#datatræet).
- **dBase-, SQLite- og CSV-filer** åbner som en [tabel](#tabeller) med poster i et vindue for sig.

En fil på over 4 MB eller et billede på over 64 MB vises som sin tekst. Indstillingerne
[Fremvisertyper](settings.md#fremvisertyper) angiver, hvilke typer der vises på en særlig måde, og med hvilke filmasker.

## Hurtigvisning

`Ctrl+Q` viser filen under markøren, hvor det andet panel står, og følger markøren, når den flytter sig. `Tab`
flytter tastaturet ind i visningen, hvor fremviserens taster virker.

![Hurtigvisning i det højre panels sted: teksten i filen LICENSE under det venstre panels markør](shots/quick-view.svg)

## Søgning

`F7` søger i filen. `Shift+F7` søger igen, og `Ctrl+F7` søger baglæns.

![Fremviserens søgeboks: teksten, den samme tekst som hex-bytes, valgmuligheder og retningen](shots/viewer-find.svg)

- *Søg efter* er den tekst, der skal søges efter. *Hex* er den samme søgning skrevet som bytes i hex-cifre; skriv på
  den linje, der passer til det, du leder efter.
- *Forskel på store/små* skelner mellem store og små bogstaver.
- *Hele ord* springer over tekst, hvor den er en del af et længere ord.
- *Retning*: *Fremad* mod filens slutning eller *Tilbage* mod dens begyndelse.

En søgning i en stor fil viser sit forløb, og *Stop*, `Esc` eller `Enter` afbryder den.

## Gå til en adresse

`F5` i hex-tilstand spørger efter en *Adresse*, en position i filen skrevet i hex, og viser filen derfra.

## Filtrér linjer

`Ctrl+G` eller *Vis > Filtrér linjer* viser kun de linjer, der indeholder en tekst.

![Boksen Filtrér linjer: teksten error og valgene Regulært udtryk, Forskel på store/små og Vend om](shots/filter-lines.svg)

- *Regulært udtryk* behandler teksten som et regulært udtryk.
- *Forskel på store/små* skelner mellem store og små bogstaver.
- *Vend om (linjer der ikke matcher)* viser de linjer, der ikke indeholder den.

## Datatræet

`Shift+F3` på en JSON-, YAML-, TOML-, XML- eller property list-fil viser dens data som et træ, og `Shift+F3` igen går
tilbage til teksten. Rækken nederst er stien til den knude, markøren står på.

![Datatræet for en JSON-fil: dens nøgler og værdier, grenene panels og servers åbne, og .panels, stien til den knude, markøren står på, nederst](shots/data-tree.svg)

| Tast | Hvad den gør |
|---|---|
| `F7` | Søger i nøgler og værdier; `Shift+F7` søger igen |
| `Ctrl+S` | Finder en nøgle, mens du skriver den |
| `Ctrl+Ins` | Kopierer knudens sti til udklipsholderen |
| `Ctrl+Shift+C` | Kopierer knudens værdi til udklipsholderen |
| `Shift+F4` | Redigerer filen |
| `Esc` | Lukker vinduet |

Menuen *Data* har de samme kommandoer og *Fold alt ud*.

## Søgning i en tabel

`F7` i tabellen søger i posterne efter en tekst. `Shift+F7` gentager søgningen.

- *Tekst at søge* er den tekst, der skal søges efter.
- *Forskel på store/små* skelner mellem store og små bogstaver.
- *Område*: *I markørens felt* leder kun i den kolonne, markøren står i, *Alle felter* i hver kolonne.
- *Retning*: *Fremad* fra markøren mod den sidste post, *Tilbage* mod den første eller *Hele området*
  fra den første post.

## Tabeller

En dBase-, SQLite- eller CSV-fil åbner som en tabel med poster.

![En CSV-fil som tabel: en overskriftsrække med fem kolonner og otte poster, og 1/8 på den nederste ramme](shots/table-view.svg)

- `F2` viser tabellens struktur: dens felter og deres typer.
- `F3` på et memofelt viser memoets tekst i en boks, hvor fremviserens taster virker.
- `F6` på en SQLite-fil beder om en forespørgsel. Kun en forespørgsel, der læser, køres; filen ændres aldrig.
- `Shift+F6` på en CSV- eller TSV-fil angiver, hvordan den deles i celler: *Skilletegn* (*Komma*, *Semikolon*, *Tab*,
  *Pipe* eller *Andet* med tegnet skrevet ved siden af), om *Første række er en overskrift*, og
  *Kodning*.
