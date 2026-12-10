# Navigator-hjælp

Navigator er en gengivelse af DOS Navigator, filhåndteringen med to paneler, til moderne terminaler. Disse sider er
dens manual: de samme filer er det, `F1` viser i Navigator.

## Kom i gang

Skærmen har en menulinje øverst, to [paneler](panels.md) med filer, en [kommandolinje](console.md) under dem og
en tastelinje på nederste linje, der nævner, hvad funktionstasterne gør. I en terminal, der melder det, viser det
at holde `Alt`, `Ctrl` eller `Shift` nede, hvad de gør med den tast.

| Tast | Hvad den gør |
|---|---|
| `Tab` | Skift mellem panelerne |
| `Enter` | Gå ind i en mappe, eller åbn en fil |
| `F3`, `F4` | [Vis](viewer.md) eller [redigér](editor.md) filen |
| `F5`, `F6` | [Kopiér, eller omdøb og flyt](file-operations.md#kopiér-og-flyt) |
| `F7` | Opret en mappe |
| `F8` | Slet |
| `F10` | Åbn menuen |
| `Ctrl+O` | Vis [konsollen](console.md) bag vinduerne |
| `Alt+X` | Afslut |
| `F1` | Hjælp til det, du er i gang med; se [Hjælp til hjælp](help.md) |

Hver kommando findes i menuerne med sin tast ved siden af. `Alt+Shift+P` finder en kommando ved at skrive en del
af dens navn.

![Menuen Fil åben under menulinjen, hver kommando med sin tast](shots/file-menu.svg)

## Indhold

Filer og mapper:

- [Paneler](panels.md): at flytte rundt, visninger, sortering, markering, informationspanelet, kolonner, filteret,
  søgning efter filer og dubletter, listefiler
- [Filhandlinger](file-operations.md): kopiering og flytning, omdøbning, sletning, fortryd, attributter, links,
  deling og sammenlægning, UU, kontrolsummer, konvertering af tekst, åbning med et andet program,
  udskrivning
- [Arkiver](archives.md): formaterne, åbning, test, oprettelse af et arkiv og udpakning fra et
- [Sammenligning](compare.md): mapper, vinduet Synkronisér, to filer
- [Mappetræer](trees.md): træet ved siden af et panel, skift af mappe, trævinduet
- [Andre steder end disken](drives.md): arkiver, servere, containere, drev, diskaftryk, papirkurven
- [At arbejde som root](as-root.md): at gøre det, du mangler rettigheder til, og root-adgang
- [Forbindelser](connections.md): linkhåndteringen, adgangskoder, værtsnøgler, portvideresendelser, gemte links
- [Bogmærker](bookmarks.md): listen og dens taster

At se på filer og ændre dem:

- [Fremviseren](viewer.md): dens taster, åbning af en fil, sider, PDF-filer og billeder, søgning, filtrering af
  linjer, datatræet, tabeller
- [Editoren](editor.md): dens taster, åbning af en fil, blokke, søg og erstat, gå til en linje, margener,
  syntaksfremhævning
- [Makroer](macros.md): optagne taster og editorens makroer

At arbejde med Navigator:

- [Kommandolinjen og konsollen](console.md): at køre kommandoer, kommandovinduer, historikkerne
- [At starte Navigator](command-line.md): valgmulighederne i kommandoen `nav`
- [Vinduer](windows.md): at skifte mellem vinduer, to visninger af én tekst, handlinger i baggrunden, at gemme
  skrivebordet, vinduelisten, kommandopaletten
- [Dialogbokse](dialogs.md): deres taster og valg af en fil
- [Kopiér og indsæt](clipboard.md): tasterne, udklipsholderens værktøjer og hvad hver terminal gør ved dem
- [Indstillinger](settings.md): hver side i Valg > Indstillinger
- [Taster og farver](customizing.md): tastebindinger, et temas farver
- [Brugermenuen og filtilknytninger](user-menu.md)
- [Udvidelser](plugins.md): aktivere, deaktivere, installere og fjerne dem, kataloget, `nav plugin`

Værktøjer:

- [Lommeregneren](calculator.md): dens fire udseender, udtryk og taster
- [Værktøjer](utilities.md): miljøet, systemoplysninger, kalenderen,
  tegntabellen, SmartPad, systemmenuen
- [Spillet](game.md): dets taster, Top Ti, dets opsætning

- [Hjælp til hjælp](help.md): hjælp, hvor du er, og dette vinduets taster
