# Dvejetainiai failai

Papildinys binaries parodo, kas yra vykdomasis failas ar biblioteka. `F3` ant tokio failo atveria jį kaip medį, taip,
kaip `F3` rodo JSON failo duomenis: šaką išskleiskite `Enter` arba `Right`, ieškokite `F7`, reikšmę nukopijuokite
`Ctrl+Shift+C`. `Shift+F3` perjungia į failo baitus, o `Alt+F3` iš karto rodo baitus.

Failas atpažįstamas iš pirmųjų baitų, ne iš pavadinimo, todėl atsidaro ir programa be plėtinio:

| Rūšis | Iš kur jis |
|---|---|
| ELF | Linux, BSD sistemos ir dauguma kitų Unix sistemų: programos, `.so` bibliotekos, `.o` objektai, branduolio moduliai |
| PE | Windows ir EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS ir iOS, įskaitant universaliuosius failus, kuriuose yra kelios architektūros |

## Kas yra medyje

- **Failas**: kelias, dydis ir rūšis.
- **Antraštė**: 32 ar 64 bitai, baitų tvarka, procesorius, tipas (programa, biblioteka, objektas), įėjimo taškas.
  ELF failams taip pat programos interpretatorius (dinaminis saistytuvas).
- **Programos antraštės**, **Sekcijos** (ELF, PE), **Įkėlimo komandos** ir **Segmentai** (Mach-O): kur kiekviena
  dalis yra faile ir atmintyje.
- **Dinaminė sekcija** (ELF): bibliotekos, kurių jam reikia, jo paties soname ir paleidimo keliai.
- **Reikalingos bibliotekos**: kiekviena biblioteka, kurią jis įkelia, ir kur ji būtų rasta šiame kompiuteryje, arba
  *nerasta*. ELF failams tai daroma taip, kaip darytų dinaminis saistytuvas: paleidimo keliai, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` ir numatytieji katalogai, imant tik to paties procesoriaus ir dydžio biblioteką. **Visos įkeltos
  bibliotekos** seka ir pačių bibliotekų poreikius, kaip tai daro `ldd`, nieko nepaleidžiant. Windows failui ieškoma
  tik jo paties kataloge.
- **Simboliai**, **Dinaminiai simboliai** (ELF, Mach-O), **Importai** ir **Eksportai** (PE): kiekvienas pavadinimas,
  jo rūšis ir adresas arba *neapibrėžtas*, kai jį teikia kita biblioteka.
- **Eilutės**: skaitomo teksto sekos faile, kaip jas randa `strings`, kiekviena po savo poslinkiu.
- **Problemos**: kas nepavyko perskaityti, kai failas sugadintas ar nukirstas. Tai, ką pavyko perskaityti, vis tiek
  rodoma.

Didelis failas skaitomas rodant langelį *Failo skaitymas*, kurį `Esc` atšaukia. Taip skaitomi tik diske esantys failai;
kitame diske `F3` rodo baitus.

Skydelio dešiniojo spustelėjimo meniu (skyriuje *Papildiniai*) ant vykdomojo failo ar bibliotekos turi *Dvejetainio
failo informacija*, kuri atveria medį net tada, kai `F3` nustatytas rodyti baitus.

## Nustatymai

`Parinktys > Nustatymai > Dvejetainiai failai`:

| Nustatymas | Ką jis daro |
|---|---|
| *F3 atveria vykdomojo failo informaciją* | Išjungus, `F3` rodo dvejetainio failo baitus kaip ir bet kurio kito failo; dešiniojo spustelėjimo meniu (skyriuje *Papildiniai*) vis tiek atveria medį |
| *Trumpiausia eilutė* | Mažiausias iš eilės einančių ženklų skaičius, laikomas eilute (iš pradžių 6) |
| *Daugiausia rodomų eilučių* | Daugiausia eilučių, kurias laiko medis (iš pradžių 50000); 0 nerodo nė vienos ir skaito greičiau |
