# Binaire bestanden

De binaries-plugin laat zien wat een uitvoerbaar bestand of een bibliotheek is. `F3` erop opent het als een boom,
zoals `F3` de gegevens van een JSON-bestand toont: open een tak met `Enter` of `Right`, zoek met `F7`, kopieer een
waarde met `Ctrl+Shift+C`. `Shift+F3` gaat naar de bytes van het bestand, en `Alt+F3` toont meteen de bytes.

Een bestand wordt herkend aan zijn eerste bytes, niet aan zijn naam, dus ook een programma zonder extensie opent:

| Soort | Waar het vandaan komt |
|---|---|
| ELF | Linux, de BSD's en de meeste andere Unix-systemen: programma's, `.so`-bibliotheken, `.o`-objecten, kernelmodules |
| PE | Windows en EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS en iOS, ook universele bestanden die meerdere architecturen bevatten |

## Wat de boom bevat

- **Bestand**: het pad, de grootte en de soort.
- **Header**: 32 of 64 bits, de bytevolgorde, de processor, het type (programma, bibliotheek, object), het
  beginpunt. Bij ELF ook de programma-interpreter (de dynamische linker).
- **Programmaheaders**, **Secties** (ELF, PE), **Laadopdrachten** en **Segmenten** (Mach-O): waar elk deel in het
  bestand en in het geheugen staat.
- **Dynamisch** (ELF): de bibliotheken die het nodig heeft, zijn eigen soname en zijn zoekpaden (run paths).
- **Benodigde bibliotheken**: elke bibliotheek die het laadt, en waar die op deze computer gevonden zou worden, of
  *niet gevonden*. Bij ELF is dit wat de dynamische linker zou doen: de zoekpaden, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` en de standaardmappen, waarbij alleen een bibliotheek voor dezelfde processor en grootte wordt
  genomen. **Alle geladen bibliotheken** volgt ook wat de bibliotheken zelf nodig hebben, zoals `ldd` doet, zonder
  iets uit te voeren. Voor een Windows-bestand wordt alleen in zijn eigen map gezocht.
- **Symbolen**, **Dynamische symbolen** (ELF, Mach-O), **Imports** en **Exports** (PE): elke naam, de soort en het
  adres, of *ongedefinieerd* wanneer een andere bibliotheek het levert.
- **Tekenreeksen**: de reeksen leesbare tekst in het bestand, zoals `strings` ze vindt, elk onder zijn offset.
- **Problemen**: wat niet gelezen kon worden, wanneer het bestand beschadigd of afgekapt is. Wat wel gelezen kon
  worden, wordt toch getoond.

Een groot bestand wordt gelezen onder een venster *Bestand lezen*, dat `Esc` annuleert. Alleen bestanden op de schijf
worden zo gelezen; op een ander station toont `F3` de bytes.

Het rechtsklikmenu van een paneel (onder *Plugins*) heeft *Binaire informatie* op een uitvoerbaar bestand of een
bibliotheek, dat de boom opent, ook wanneer `F3` is ingesteld om de bytes te tonen.

## Instellingen

`Opties > Instellingen > Binaire bestanden`:

| Instelling | Wat hij doet |
|---|---|
| *F3 opent de informatie van een uitvoerbaar bestand* | Uit: `F3` toont de bytes van een binair bestand zoals van elk ander bestand; het rechtsklikmenu (onder *Plugins*) opent nog steeds de boom |
| *Kortste tekenreeks* | Het kleinste aantal tekens op een rij dat als tekenreeks telt (aanvankelijk 6) |
| *Meeste getoonde tekenreeksen* | Het grootste aantal tekenreeksen dat de boom bevat (aanvankelijk 50000); 0 toont er geen en leest sneller |
