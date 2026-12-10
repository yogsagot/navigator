# Visningen

`F3` viser filen under markøren uten å endre den. Den åpnes med en gang, uansett hvor stor filen er.

![Visningen på en Python-fil, med farget tekst og plasseringen i filen på den nederste rammen](shots/viewer.svg)

## Taster

| Tast | Hva den gjør |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Ruller |
| `F2` | Bryter lange linjer, eller slutter å bryte dem |
| `F4` | Bytter mellom tekst, hex og dump |
| `F5` | Går til en adresse |
| `F6` | Endrer tegnfilteret |
| `F7` | Søker; `Shift+F7` søker på nytt, `Ctrl+F7` bakover |
| `Shift+F3` | Viser en Markdown-, HTML- eller lignende fil gjengitt, eller som kildetekst |
| `Shift+F4` | Redigerer filen |
| `Shift+F5` | Lagrer filen under et annet navn |
| `Shift+F6` | Velger kodingen teksten leses i |
| `Ctrl+T` | Følger slutten av en fil som vokser |
| `Ctrl+G` | Viser bare linjene som samsvarer med en tekst |
| `Alt+PgDn` | Viser listen over filer som er vist tidligere |
| `Esc`, `F3` | Lukker visningen |

![Den samme filen i hex-modus: forskyvningen, bytene og tegnene de utgjør](shots/viewer-hex.svg)

De samme kommandoene finnes i menyen *Vis*, som er på menylinjen mens en visning er åpen.

I hex-modus kan du endre byte: skriv hex-sifre over dem, eller trykk `Tab` og skriv tegn. `Shift+F2` skriver
endringene til filen.

## Åpne en fil

| Tast eller valg | Hva det gjør |
|---|---|
| `F3`, *Fil > Vis > Som den er* | Viser filen under markøren slik filtypen vises best, se nedenfor |
| `Alt+F3`, *Fil > Vis > Annen visning* | Viser den i Navigators visning, aldri som tabell, arkiv eller med programmet i `viewers.ini` |
| *Fil > Vis > Som tekst*, *Som hex* | Åpner visningen i tekst- eller hex-modus |
| *Fil > Vis > Som database* | Åpner en dBase- eller SQLite-fil som en [tabell](#tabeller), uansett navn |
| *Fil > Vis > Som regneark* | Åpner en CSV- eller TSV-fil som en tabell |
| *Fil > Vis > Åpne* | Viser en fil du velger i en [filboks](dialogs.md#å-velge-en-fil), uten at filbehandleren trengs |
| `Alt+PgDn` | Viser en fil fra listen over filer som er vist tidligere |

`F3` åpner en dBase-, SQLite- eller CSV-fil som en tabell og går inn i et arkiv, slik `Enter` gjør. Ellers, når
`viewers.ini` nevner et program for filen, er det programmet som viser den
([filtilknytninger](user-menu.md#filtilknytninger)); ellers er det Navigators visning. Hvis *Intern visning* ikke er
avmerket på siden [System](settings.md#system) i innstillingene, kjører `F3` programmet i `viewers.ini`, ellers
`$PAGER`.

`F3` på en mappe teller størrelsen på alt i den.

## Hva som vises spesielt

Noen filer vises som noe annet enn teksten sin. `Shift+F3`, eller *Vis > Gjengitt visning*, bytter mellom det og
filens egen tekst; et merke på den nederste rammen, for eksempel `{Markdown}`, er gjennomstreket mens du ser
teksten, og et klikk på det bytter også.

![En Markdown-fil vist som en side: en understreket overskrift, et avsnitt, en liste med punkter og en tabell, og {Markdown} på den nederste rammen](shots/markup-view.svg)

- **Markdown og HTML** vises som en side: overskrifter, lister, tabeller, sitater og kodeblokker
  er lagt ut, og avsnittene brytes til vinduets bredde. Terminalen din kan åpne en lenke på siden.
  Et søk med `F7` søker i filens egen tekst og viser stedet på siden.
- Med [programtillegget](plugins.md) *documents* vises også **reStructuredText-, EPUB-, Word- og OpenDocument-filer** som en side,
  og **en PDF** som teksten sin, side for side: bilder i den utelates, og `F7` finner ikke teksten i en PDF, som er
  pakket inne i filen.
- **ANSI-kunst** (`.ans`) males i sine egne farger, slik en DOS-skjerm eller en BBS tegnet den: blokkene og strekene
  fra tegntabell 437, de seksten VGA-fargene og markørbevegelsene. `Shift+F3` viser escape-kodene i stedet.
- **Et bilde** tegnes som et bilde på en terminal som kan tegne det, gjennom kittys grafikkprotokoll eller
  sixel. De fleste bildetyper trenger Python-pakken Pillow (`pip install navigator-fm[images]`);
  uten den tegnes bare en PNG på kitty. Ellers vises bildets byte. `--graphics` på
  [kommandolinjen](command-line.md#farger-og-tegn) forteller hva terminalen kan når det går galt å spørre den.
- **JSON, YAML, TOML, XML og property lists** åpnes som tekst, og `Shift+F3` viser dem som et [datatre](#datatreet).
- **dBase-, SQLite- og CSV-filer** åpnes som en [tabell](#tabeller) med oppføringer i et eget vindu.

En fil større enn 4 MB, eller et bilde større enn 64 MB, vises som tekst. Innstillingene
[Visningstyper](settings.md#visningstyper) sier hvilke typer som vises spesielt, og med hvilke filmasker.

## Hurtigvisning

`Ctrl+Q` viser filen under markøren i det andre panelets sted, og følger markøren når den flytter seg. `Tab`
flytter tastaturet inn i visningen, der visningens taster virker.

![Hurtigvisning i det høyre panelets sted: teksten i filen LICENSE under det venstre panelets markør](shots/quick-view.svg)

## Søke

`F7` søker i filen. `Shift+F7` søker på nytt og `Ctrl+F7` søker bakover.

![Visningens søkeboks: teksten, den samme teksten som hex-byte, valg og retningen](shots/viewer-find.svg)

- *Søk etter* er teksten det skal søkes etter. *Hex* er det samme søket skrevet som byte i hex-sifre; skriv i den
  linjen som passer best til det du leter etter.
- *Skill store/små* skiller store bokstaver fra små.
- *Hele ord* hopper over teksten der den er en del av et lengre ord.
- *Retning*: *Fremover* mot slutten av filen, eller *Bakover* mot starten.

Et søk i en stor fil viser fremdriften, og *Stopp*, `Esc` eller `Enter` avslutter det.

## Gå til en adresse

`F5` i hex-modus spør etter en *Adresse*, en posisjon i filen skrevet i hex, og viser filen derfra.

## Filtrere linjer

`Ctrl+G`, eller *Vis > Filtrer linjer*, viser bare linjene som inneholder en tekst.

![Boksen Filtrer linjer: teksten error, og valgene Regulært uttrykk, Skill store/små og Inverter](shots/filter-lines.svg)

- *Regulært uttrykk* tolker teksten som et regulært uttrykk.
- *Skill store/små* skiller store bokstaver fra små.
- *Inverter (linjer som ikke samsvarer)* viser linjene som ikke inneholder den.

## Datatreet

`Shift+F3` på en JSON-, YAML-, TOML-, XML- eller property-list-fil viser dataene som et tre, og `Shift+F3` igjen
går tilbake til teksten. Raden nederst er stien til noden under markøren.

![Datatreet til en JSON-fil: nøklene og verdiene, grenene panels og servers åpne, og .panels, stien til noden under markøren, nederst](shots/data-tree.svg)

| Tast | Hva den gjør |
|---|---|
| `F7` | Søker i nøkler og verdier; `Shift+F7` søker på nytt |
| `Ctrl+S` | Finner en nøkkel mens du skriver den |
| `Ctrl+Ins` | Kopierer nodens sti til utklippstavlen |
| `Ctrl+Shift+C` | Kopierer nodens verdi til utklippstavlen |
| `Shift+F4` | Redigerer filen |
| `Esc` | Lukker vinduet |

Menyen *Data* har de samme kommandoene, og *Brett ut alt*.

## Søke i en tabell

`F7` i tabellen søker i oppføringene etter en tekst. `Shift+F7` gjentar søket.

- *Tekst å søke* er teksten det skal søkes etter.
- *Skill store/små* skiller store bokstaver fra små.
- *Område*: *I markørens felt* ser bare i kolonnen markøren står i, *Alle felt* i hver kolonne.
- *Retning*: *Fremover* fra markøren mot den siste oppføringen, *Bakover* mot den første, eller *Hele området*
  fra den første oppføringen.

## Tabeller

En dBase-, SQLite- eller CSV-fil åpnes som en tabell med oppføringer.

![En CSV-fil som tabell: en overskriftsrad med fem kolonner og åtte oppføringer, og 1/8 på den nederste rammen](shots/table-view.svg)

- `F2` viser tabellens struktur: feltene og typene deres.
- `F3` på et memofelt viser memoets tekst i en boks, der visningens taster virker.
- `F6` på en SQLite-fil ber om en spørring. Bare en spørring som leser, kjøres; filen endres aldri.
- `Shift+F6` på en CSV- eller TSV-fil bestemmer hvordan den deles i celler: *Skilletegn* (*Komma*, *Semikolon*,
  *Tab*, *Pipe*, eller *Annet* med tegnet skrevet ved siden av), om *Første rad er en overskrift*, og
  *Koding*.
