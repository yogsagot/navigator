# Binære filer

Pluginet binaries viser, hvad en programfil eller et bibliotek er. `F3` på en sådan fil åbner den som et træ, på samme
måde som `F3` viser en JSON-fils data: åbn en gren med `Enter` eller `Right`, søg med `F7`, kopiér en værdi med
`Ctrl+Shift+C`. `Shift+F3` skifter til filens bytes, og `Alt+F3` viser bytene fra starten.

En fil genkendes på sine første bytes, ikke på sit navn, så et program uden filendelse åbner også:

| Slags | Hvor den kommer fra |
|---|---|
| ELF | Linux, BSD-systemerne og de fleste andre Unix-systemer: programmer, `.so`-biblioteker, `.o`-objekter, kernemoduler |
| PE | Windows og EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS og iOS, også universelle filer, der rummer flere arkitekturer |

## Hvad træet indeholder

- **Fil**: stien, størrelsen og slagsen.
- **Header**: 32 eller 64 bit, byterækkefølgen, processoren, typen (program, bibliotek, objekt), indgangspunktet. For
  ELF også programfortolkeren (den dynamiske linker).
- **Programheadere**, **Sektioner** (ELF, PE), **Indlæsningskommandoer** og **Segmenter** (Mach-O): hvor hver del
  ligger i filen og i hukommelsen.
- **Dynamisk** (ELF): de biblioteker, den kræver, dens eget soname og dens kørselsstier.
- **Krævede biblioteker**: hvert bibliotek, den indlæser, og hvor det ville blive fundet på denne computer, eller *ikke
  fundet*. For ELF er det det, den dynamiske linker ville gøre: kørselsstierne, `LD_LIBRARY_PATH`, `/etc/ld.so.cache`
  og standardmapperne, og kun et bibliotek til samme processor og samme bitbredde tages. **Alle indlæste biblioteker**
  følger også bibliotekernes egne behov, som `ldd` gør, uden at køre noget. For en Windows-fil søges der kun i dens egen
  mappe.
- **Symboler**, **Dynamiske symboler** (ELF, Mach-O), **Importer** og **Eksporter** (PE): hvert navn, dets slags og
  dets adresse, eller *udefineret*, når et andet bibliotek leverer det.
- **Strenge**: forløbene af læsbar tekst i filen, som `strings` finder dem, hver under sin offset.
- **Problemer**: hvad der ikke kunne læses, når filen er beskadiget eller afkortet. Det, der kunne læses, vises stadig.

En stor fil læses under en *Læser fil*-dialogboks, som `Esc` annullerer. Kun filer på disken læses på denne måde; på et
andet drev viser `F3` bytene.

Et panels højrekliksmenu har (under *Plugins*) *Binær information* på en programfil eller et bibliotek, som åbner træet,
også når `F3` er sat til at vise bytene.

## Indstillinger

`Valg > Indstillinger > Binære filer`:

| Indstilling | Hvad den gør |
|---|---|
| *F3 åbner en programfils information* | Slået fra viser `F3` en binær fils bytes, som den gør for enhver fil; højrekliksmenuen (under *Plugins*) åbner stadig træet |
| *Korteste streng* | Det mindste antal tegn i træk, der tælles som en streng (6 fra start) |
| *Flest viste strenge* | Det største antal strenge, træet rummer (50000 fra start); 0 viser ingen og læser hurtigere |
