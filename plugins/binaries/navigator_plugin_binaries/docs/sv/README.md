# Binärfiler

Insticksprogrammet binaries visar vad en körbar fil eller ett bibliotek är. `F3` på en sådan fil öppnar den som ett
träd, på samma sätt som `F3` visar en JSON-fils data: öppna en gren med `Enter` eller `Right`, sök med `F7`, kopiera
ett värde med `Ctrl+Shift+C`. `Shift+F3` byter till filens byte, och `Alt+F3` visar byten redan från början.

En fil känns igen på sina första byte, inte på sitt namn, så även ett program utan filändelse öppnas:

| Typ | Var den kommer ifrån |
|---|---|
| ELF | Linux, BSD-systemen och de flesta andra Unix-system: program, `.so`-bibliotek, `.o`-objekt, kärnmoduler |
| PE | Windows och EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS och iOS, inklusive universella filer som rymmer flera arkitekturer |

## Vad trädet innehåller

- **Fil**: sökvägen, storleken och typen.
- **Huvud**: 32 eller 64 bitar, byteordningen, processorn, typen (program, bibliotek, objekt), startpunkten. För ELF
  även programtolken (den dynamiska länkaren).
- **Programhuvuden**, **Sektioner** (ELF, PE), **Laddningskommandon** och **Segment** (Mach-O): var varje del ligger i
  filen och i minnet.
- **Dynamiskt** (ELF): biblioteken den behöver, dess eget soname och dess sökvägar för körning.
- **Nödvändiga bibliotek**: varje bibliotek den läser in, och var det skulle hittas på den här datorn, eller *hittades
  inte*. För ELF är det vad den dynamiska länkaren skulle göra: sökvägarna för körning, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` och standardkatalogerna, och bara ett bibliotek för samma processor och storlek tas.
  **Alla inlästa bibliotek** följer även bibliotekens egna behov, som `ldd` gör, utan att köra något. För en
  Windows-fil letas bara i dess egen katalog.
- **Symboler**, **Dynamiska symboler** (ELF, Mach-O), **Importer** och **Exporter** (PE): varje namn, dess typ och dess
  adress, eller *odefinierad* när ett annat bibliotek tillhandahåller det.
- **Strängar**: följderna av läsbar text i filen, som `strings` hittar dem, var och en under sin position.
- **Problem**: det som inte kunde läsas, när filen är skadad eller avkortad. Det som kunde läsas visas ändå.

En stor fil läses under en *Läser fil*-ruta, som `Esc` avbryter. Bara filer på disken läses på det här sättet; på en
annan enhet visar `F3` byten.

En panels högerklicksmeny (under *Insticksprogram*) har *Binärinformation* på en körbar fil eller ett bibliotek, som
öppnar trädet även när `F3` är inställd på att visa byten.

## Inställningar

`Alternativ > Inställningar > Binärfiler`:

| Inställning | Vad den gör |
|---|---|
| *F3 öppnar en körbar fils information* | Avslagen visar `F3` en binärfils byte som för vilken fil som helst; högerklicksmenyn (under *Insticksprogram*) öppnar fortfarande trädet |
| *Kortaste sträng* | Det minsta antalet tecken i följd som räknas som en sträng (6 från början) |
| *Flest listade strängar* | Det största antalet strängar trädet rymmer (50000 från början); 0 listar inga och läser snabbare |
