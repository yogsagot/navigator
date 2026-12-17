# Binārie faili

Bināro failu spraudnis parāda, kas ir izpildāms fails vai bibliotēka. `F3` uz tāda atver to kā koku, tāpat kā `F3`
parāda JSON faila datus: zaru atver ar `Enter` vai `Right`, meklē ar `F7`, vērtību kopē ar `Ctrl+Shift+C`.
`Shift+F3` pārslēdz uz faila baitiem, un `Alt+F3` uzreiz parāda baitus.

Failu atpazīst pēc tā pirmajiem baitiem, nevis pēc nosaukuma, tāpēc atveras arī programma bez paplašinājuma:

| Veids | No kurienes tas nāk |
|---|---|
| ELF | Linux, BSD sistēmas un vairums citu Unix sistēmu: programmas, `.so` bibliotēkas, `.o` objekti, kodola moduļi |
| PE | Windows un EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS un iOS, ieskaitot universālos failus, kuros ir vairākas arhitektūras |

## Kas ir kokā

- **Fails**: ceļš, izmērs un veids.
- **Galvene**: 32 vai 64 biti, baitu secība, procesors, tips (programma, bibliotēka, objekts), ieejas punkts. ELF
  failam arī programmas interpretators (dinamiskais saistītājs).
- **Programmas galvenes**, **Sadaļas** (ELF, PE), **Ielādes komandas** un **Segmenti** (Mach-O): kur katra daļa
  atrodas failā un atmiņā.
- **Dinamiskā sadaļa** (ELF): bibliotēkas, kas tam vajadzīgas, tā paša soname un palaišanas ceļi.
- **Vajadzīgās bibliotēkas**: katra bibliotēka, ko tas ielādē, un kur tā šajā datorā tiktu atrasta, vai *nav
  atrasta*. ELF failam tas ir tas, ko darītu dinamiskais saistītājs: palaišanas ceļi, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` un noklusētās direktorijas, ņemot tikai tāda paša procesora un izmēra bibliotēku. **Visas
  ielādētās bibliotēkas** seko arī pašu bibliotēku vajadzībām, kā to dara `ldd`, neko nepalaižot. Windows failam
  meklē tikai tā paša direktorijā.
- **Simboli**, **Dinamiskie simboli** (ELF, Mach-O), **Importi** un **Eksporti** (PE): katrs nosaukums, tā veids un
  adrese, vai *nedefinēts*, ja to sniedz cita bibliotēka.
- **Virknes**: lasāma teksta posmi failā, kā tos atrod `strings`, katra zem savas nobīdes.
- **Problēmas**: tas, ko nevarēja nolasīt, ja fails ir bojāts vai nogriezts. Tas, ko varēja nolasīt, tik un tā tiek
  rādīts.

Lielu failu lasa ar lodziņu *Lasa failu*, ko `Esc` atceļ. Šādi lasa tikai diskā esošus failus; citā diskā `F3`
parāda baitus.

Paneļa labā klikšķa izvēlnē (zem *Spraudņi*) uz izpildāma faila vai bibliotēkas ir *Bināro failu informācija*, kas
atver koku arī tad, ja `F3` ir iestatīts rādīt baitus.

## Uzstādījumi

`Iestatījumi > Uzstādījumi > Binārie faili`:

| Uzstādījums | Ko tas dara |
|---|---|
| *F3 atver izpildāmā faila informāciju* | Ja izslēgts, `F3` rāda binārā faila baitus tāpat kā jebkuram failam; labā klikšķa izvēlne (zem *Spraudņi*) koku tik un tā atver |
| *Īsākā virkne* | Mazākais pēc kārtas esošo rakstzīmju skaits, ko uzskata par virkni (sākumā 6) |
| *Lielākais parādāmo virkņu skaits* | Lielākais virkņu skaits, ko koks satur (sākumā 50000); 0 neparāda nevienu un lasa ātrāk |
