# Binærfiler

Binaries-utvidelsen viser hva en kjørbar fil eller et bibliotek er. `F3` på en slik fil åpner den som et tre, slik
`F3` viser dataene i en JSON-fil: åpne en gren med `Enter` eller `Right`, søk med `F7`, kopier en verdi med
`Ctrl+Shift+C`. `Shift+F3` går over til filens byte, og `Alt+F3` viser bytene med en gang.

En fil gjenkjennes på de første bytene sine, ikke på navnet, så også et program uten filendelse åpnes:

| Type | Hvor den kommer fra |
|---|---|
| ELF | Linux, BSD-ene og de fleste andre Unix-systemer: programmer, `.so`-biblioteker, `.o`-objekter, kjernemoduler |
| PE | Windows og EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS og iOS, også universelle filer som inneholder flere arkitekturer |

## Hva treet inneholder

- **Fil**: stien, størrelsen og typen.
- **Hode**: 32 eller 64 bit, byte-rekkefølgen, prosessoren, typen (program, bibliotek, objekt), inngangspunktet. For
  ELF også programtolken (den dynamiske lenkeren).
- **Programhoder**, **Seksjoner** (ELF, PE), **Lastekommandoer** og **Segmenter** (Mach-O): hvor hver del ligger i
  filen og i minnet.
- **Dynamisk** (ELF): bibliotekene den trenger, sitt eget soname og kjørestiene sine.
- **Nødvendige biblioteker**: hvert bibliotek den laster, og hvor det ville blitt funnet på denne datamaskinen, eller
  *ikke funnet*. For ELF er dette det den dynamiske lenkeren ville gjort: kjørestiene, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` og standardkatalogene, og bare et bibliotek for samme prosessor og størrelse tas. **Alle
  innlastede biblioteker** følger også bibliotekenes egne behov, slik `ldd` gjør, uten å kjøre noe. For en
  Windows-fil letes det bare i dens egen katalog.
- **Symboler**, **Dynamiske symboler** (ELF, Mach-O), **Importer** og **Eksporter** (PE): hvert navn, typen og
  adressen, eller *udefinert* når et annet bibliotek leverer det.
- **Strenger**: sekvensene av lesbar tekst i filen, slik `strings` finner dem, hver under sin forskyvning.
- **Problemer**: det som ikke kunne leses, når filen er skadet eller avkuttet. Det som kunne leses, vises likevel.

En stor fil leses under en *Leser fil*-boks, som `Esc` avbryter. Bare filer på disken leses på denne måten; på en
annen stasjon viser `F3` bytene.

Høyreklikkmenyen i et panel (under *Utvidelser*) har *Binærinformasjon* på en kjørbar fil eller et bibliotek, som
åpner treet selv når `F3` er satt til å vise bytene.

## Innstillinger

`Alternativer > Innstillinger > Binærfiler`:

| Innstilling | Hva den gjør |
|---|---|
| *F3 åpner informasjonen om en kjørbar fil* | Av: `F3` viser bytene i en binærfil slik den gjør for alle filer; høyreklikkmenyen (under *Utvidelser*) åpner fortsatt treet |
| *Korteste streng* | Det minste antallet tegn på rad som regnes som en streng (6 i utgangspunktet) |
| *Flest viste strenger* | Det største antallet strenger treet inneholder (50000 i utgangspunktet); 0 viser ingen og leser raskere |
