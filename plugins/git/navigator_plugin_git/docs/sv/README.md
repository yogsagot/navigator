# Git

Insticksprogrammet git ger Navigator git: varje fils status och grenen i panelerna, och PyCharms git-verktyg --
historiken för ett förråd med dess grenar, ett fönster för att köa och checka in ändringar, och grenrutan. Det arbetar
med det förråd som den aktiva panelen står i och kör kommandot `git` självt, så det behöver bara git installerat och
inget annat.

| Kommando | Tangent | Vad det öppnar |
|---|---|---|
| `Verktyg > Insticksprogram > Git > Logg` | `Ctrl+Shift+G` | [Loggen](#loggen) |
| `Verktyg > Insticksprogram > Git > Commit...` | `Alt+Shift+G` | [Commit-fönstret](#commit-fönstret) |
| `Verktyg > Insticksprogram > Git > Grenar...` | `Ctrl+Shift+B` | [Grenar](#grenar) |

En tangent som ett annat insticksprogram eller dina egna tangentbindningar redan använder lämnas fri;
`Alternativ > Konfiguration > Tangentbindningar` listar fönstrens tangenter under *Git-logg* och *Git-commit*. Utanför
ett förråd är kommandona gråa, och menyn säger varför. En fils högerklicksmeny i en panel (under *Insticksprogram*) har
*Git: historik för den här filen*, som öppnar Loggen för just den filen.

## Loggen

Grenarna står till vänster: *Alla grenar*, den utcheckade (*HEAD*), de lokala, fjärrgrenarna ordnade efter fjärrförråd,
och taggarna. `Enter` på en av dem visar dess historik.

Incheckningarna står till höger, nyast först, var och en med incheckningsgrafen, grenarna och taggarna som pekar på den,
ämnesraden, författare, datum och kort hash. Det du skriver hamnar i raden *Filter* ovanför dem, som behåller de
incheckningar vars ämnesrad, författare eller hash innehåller varje skrivet ord. Loggen läser så många incheckningar som
`Alternativ > Inställningar > Git` anger (1000 från början).

Under incheckningarna står den som markören står på (dess hash, författare, datum och hela meddelande) och filerna den
ändrade. `Enter` eller `F3` på en fil visar den sida vid sida med dess version före incheckningen.

| Tangent | Vad den gör |
|---|---|
| `Tab`, `Shift+Tab` | Flytta mellan grenarna, incheckningarna och filerna |
| `Enter` | På en gren: visa dess historik; på en incheckning: gå till dess filer; på en fil: visa dess ändringar |
| `F3` | Filen under markören bredvid dess version före incheckningen |
| `Ctrl+A` | Alla grenars historik |
| `Ctrl+R` | Läs förrådet igen |
| `Esc` | Stäng fönstret |

## Commit-fönstret

Ändringarna i arbetsträdet, under *Konflikter*, *Köade*, *Ändringar* och *Ospårade*, varje fil med den bokstav
panelerna ger den: `M` ändrad, `A` tillagd, `D` raderad, `R` omdöpt, `?` ospårad, `U` i konflikt. En fil som ändrats
både i det köade och efter det listas två gånger.

| Tangent | Vad den gör |
|---|---|
| `Space`, `Ins` | Köa filen under markören, eller ta bort den ur kön om den är köad; på en grupps rubrik hela gruppen. Att köa en fil i konflikt markerar den som löst |
| `Gray +`, `Gray -` | Köa alla ändringar, ta bort allt ur kön |
| `Enter`, `F3` | Filen bredvid dess andra version: en köad fil bredvid HEAD:s, de andra bredvid den köade |
| `F4` | Redigera filen |
| `Ctrl+Enter` | Checka in |
| `Ctrl+R` | Läs arbetsträdet igen |

Skriv meddelandet i raden *Meddelande*, eller hela det i Navigators redigerare med knappen *Meddelande*: spara det där,
så tar fönstret tillbaka det. Kryssa i *Ändra förra* för att ändra den senaste incheckningen i stället för att göra en
ny; ett tomt meddelande fylls då med den senaste incheckningens. *Commit* är grå tills något är köat och det finns ett
meddelande. *Återställ* tar efter en fråga tillbaka ändringarna i filen under markören (eller i en hel grupp, på dess
rubrik); filer som git inte spårar lämnas orörda.

Fönstret läser arbetsträdet igen varje gång Navigator sparar en fil eller är klar med att kopiera, flytta eller radera.

Andra insticksprogram kan lägga till sätt att skriva meddelandet i fönstrets meny *Git*: insticksprogrammet assistants
*Föreslå meddelande (Assistent)* skriver ett utifrån det som är köat.

## Grenar

En ruta med grenarna: den utcheckade är dess rubrik, sedan kommer *Ny gren*, *Checka ut tagg eller revision*, de lokala
grenarna och fjärrgrenarna. Att välja en gren öppnar det som kan göras med den:

- *Checka ut* byter till den. En fjärrgren checkas ut som en ny lokal gren som följer den.
- *Ny gren härifrån* skapar en gren som börjar där och checkar ut den.
- *Slå ihop med aktuell* slår ihop den med den utcheckade grenen. När sammanslagningen stannar på konflikter säger en ruta
  det: lös dem, köa filerna i Commit-fönstret och checka in.
- *Byt namn* byter namn på en lokal gren.
- *Ta bort* tar efter en fråga bort en lokal gren. En gren vars incheckningar inte finns på någon annan gren tas bort
  först efter en andra fråga.

När git vägrar (till exempel för ändringar i arbetsträdet som en utcheckning skulle skriva över) visas dess eget
meddelande. Efter varje ändring läser panelerna och insticksprogrammets öppna fönster förrådet igen.

## Status i panelerna

I ett git-arbetsträd slutar varje fil och katalog som en panel listar med en bokstav, i färgerna från posterna *VCS* i
`Alternativ > Färger`:

| Bokstav | Betydelse |
|---|---|
| `M` | Ändrad |
| `A` | Tillagd (köad) |
| `D` | Raderad |
| `R` | Omdöpt eller kopierad |
| `?` | Ospårad |
| `!` | Ignorerad |
| `U` | Ej sammanslagen: en konflikt att lösa |

En katalog får den starkaste bokstaven av det som ändrats under den (`U`, sedan `M`, `D`, `R`, `A`, `?`); en ignorerad
fil säger ingenting om sin katalog. Panelens rubrik namnger grenen och hur långt den ligger före och efter sin
uppströmsgren (`main ↑2↓1`; ett frånkopplat HEAD visar sin incheckning), och rubrikens verktygstips säger samma sak i
ord. Grenen ger vika innan sökvägen skulle kortas så mycket att den inte går att läsa.

Git läses efter varje listning, i insticksprogrammets egen tråd, så en långsam `git status` håller aldrig upp en panel.
Med *Uppdatera paneler automatiskt* påslaget (`Alternativ > Filhanterare > Inställningar`) syns en `git add` eller
`git commit` som görs utanför Navigator direkt. Bara den lokala disken läses, aldrig ett arkiv eller en *Sök:*-listning.

## Inställningar

`Alternativ > Inställningar > Git`:

| Inställning | Vad den gör |
|---|---|
| *Commits som läses åt gången* | Hur många incheckningar Loggen läser |
| *Rita commit-grafen* | Grafen bredvid ämnesraderna |
| *Öppna loggen med alla grenar* | Loggen börjar med alla grenars historik, annars med den utcheckade grenen |
| *Git-status* | Varje fils bokstav och grenen i panelerna ([Status i panelerna](#status-i-panelerna)) |
