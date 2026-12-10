# Hjelp for Navigator

Navigator er en gjenskaping av filbehandleren DOS Navigator med to paneler, for moderne terminaler. Disse sidene er
manualen: de samme filene vises av `F1` inne i Navigator.

## Komme i gang

Skjermen har en menylinje øverst, to [paneler](panels.md) med filer, en [kommandolinje](console.md) under dem og en
tastelinje på nederste linje som sier hva funksjonstastene gjør. I en terminal som melder fra om det, viser
tastelinjen hva `Alt`, `Ctrl` og `Shift` gjør når de holdes nede.

| Tast | Hva den gjør |
|---|---|
| `Tab` | Bytt mellom panelene |
| `Enter` | Gå inn i en mappe, eller åpne en fil |
| `F3`, `F4` | [Vis](viewer.md) eller [rediger](editor.md) filen |
| `F5`, `F6` | [Kopier, eller gi nytt navn og flytt](file-operations.md#kopier-og-flytt) |
| `F7` | Lag en mappe |
| `F8` | Slett |
| `F10` | Åpne menyen |
| `Ctrl+O` | Vis [konsollen](console.md) bak vinduene |
| `Alt+X` | Avslutt |
| `F1` | Hjelp om det du holder på med; se [Hjelp om hjelpen](help.md) |

Hver kommando finnes i menyene, med tasten ved siden av. `Alt+Shift+P` finner en kommando når du skriver en del av
navnet.

![Menyen Fil åpen under menylinjen, hver kommando med sin tast](shots/file-menu.svg)

## Innhold

Filer og mapper:

- [Paneler](panels.md): å bevege seg, visninger, sortering, merking, informasjonspanelet, kolonner, filteret, søk
  etter filer og duplikater, listefiler
- [Filoperasjoner](file-operations.md): kopiering og flytting, nytt navn, sletting, angre, attributter, lenker,
  deling og sammenslåing, UU, sjekksummer, konvertering av tekst, åpning med et annet program, utskrift
- [Arkiver](archives.md): formatene, åpning, testing, å lage et arkiv og å pakke ut fra et
- [Sammenligning](compare.md): mapper, vinduet Synkroniser, to filer
- [Mappetrær](trees.md): treet ved siden av et panel, bytte mappe, tre-vinduet
- [Andre steder enn disken](drives.md): arkiver, servere, containere, volumer, diskavbilder, papirkurven
- [Å arbeide som root](as-root.md): å gjøre det du mangler tillatelse til, og root-tilgang
- [Tilkoblinger](connections.md): koblingsbehandleren, passord, vertsnøkler, portvideresending, lagrede koblinger
- [Bokmerker](bookmarks.md): listen og tastene

Å se på filer og endre dem:

- [Visningen](viewer.md): tastene, å åpne en fil, sider, PDF-er og bilder, søking, filtrering av linjer,
  datatreet, tabeller
- [Redigereren](editor.md): tastene, å åpne en fil, blokker, søk og erstatning, gå til en linje, marger,
  syntaksutheving
- [Makroer](macros.md): innspilte taster, og redigererens makroer

Å arbeide med Navigator:

- [Kommandolinjen og konsollen](console.md): å kjøre kommandoer, kommandovinduer, historikkene
- [Å starte Navigator](command-line.md): valgene til kommandoen `nav`
- [Vinduer](windows.md): å bytte mellom vinduer, to visninger av én tekst, operasjoner i bakgrunnen, å lagre
  skrivebordet, vindulisten, kommandopaletten
- [Dialogbokser](dialogs.md): tastene deres, og å velge en fil
- [Kopiering og liming](clipboard.md): tastene, utklippstavle-verktøyene, og hva hver terminal gjør med dem
- [Innstillinger](settings.md): hver side i Alternativer > Innstillinger
- [Taster og farger](customizing.md): tastebindinger, fargene i et tema
- [Brukermenyen og filtilknytninger](user-menu.md)
- [Programtillegg](plugins.md): aktivere, deaktivere, installere og fjerne dem, katalogen, `nav plugin`

Verktøy:

- [Kalkulatoren](calculator.md): de fire utseendene, uttrykk og taster
- [Verktøy](utilities.md): miljøet, systeminformasjon, kalenderen,
  tegntabellen, SmartPad, systemmenyen
- [Spillet](game.md): tastene, Topp ti, oppsettet

- [Hjelp om hjelpen](help.md): hjelp der du er, og tastene i dette vinduet
