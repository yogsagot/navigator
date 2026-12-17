# Binarët

Shtojca binaries tregon se çfarë është një skedar i ekzekutueshëm ose një bibliotekë. `F3` mbi të e hap si pemë,
ashtu siç `F3` tregon të dhënat e një skedari JSON: një degë hapet me `Enter` ose `Right`, kërkohet me `F7`, një
vlerë kopjohet me `Ctrl+Shift+C`. `Shift+F3` kalon te bajtet e skedarit, ndërsa `Alt+F3` i tregon bajtet që në fillim.

Një skedar njihet nga bajtet e para, jo nga emri, prandaj hapet edhe një program pa prapashtesë:

| Lloji | Nga vjen |
|---|---|
| ELF | Linux, sistemet BSD dhe shumica e sistemeve të tjera Unix: programe, biblioteka `.so`, objekte `.o`, module të kernelit |
| PE | Windows dhe EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS dhe iOS, përfshirë skedarët universalë që mbajnë disa arkitektura |

## Çfarë mban pema

- **Skedar**: shtegu, madhësia dhe lloji.
- **Koka**: 32 ose 64 bit, rendi i bajteve, procesori, tipi (program, bibliotekë, objekt), pika e hyrjes. Për ELF,
  edhe interpretuesi i programit (lidhësi dinamik).
- **Kokat e programit**, **Seksionet** (ELF, PE), **Komandat e ngarkimit** dhe **Segmentet** (Mach-O): ku ndodhet
  secila pjesë në skedar dhe në memorie.
- **Dinamike** (ELF): bibliotekat që i duhen, soname-i i vet dhe shtigjet e kërkimit.
- **Bibliotekat e nevojshme**: secila bibliotekë që ngarkon dhe ku do të gjendej në këtë kompjuter, ose *nuk u gjet*.
  Për ELF kjo është ajo që do të bënte lidhësi dinamik: shtigjet e kërkimit, `LD_LIBRARY_PATH`, `/etc/ld.so.cache`
  dhe direktoritë e parazgjedhura, duke marrë vetëm një bibliotekë të të njëjtit procesor dhe të së njëjtës madhësi.
  **Të gjitha bibliotekat e ngarkuara** ndjek edhe nevojat e vetë bibliotekave, siç bën `ldd`, pa ekzekutuar asgjë.
  Për një skedar Windows kërkohet vetëm në direktorinë e vet.
- **Simbolet**, **Simbolet dinamike** (ELF, Mach-O), **Importet** dhe **Eksportet** (PE): secili emër, lloji dhe
  adresa e tij, ose *i papërcaktuar* kur e jep një bibliotekë tjetër.
- **Vargjet**: copat e tekstit të lexueshëm në skedar, siç i gjen `strings`, secila nën zhvendosjen e vet.
- **Problemet**: çfarë nuk u lexua dot, kur skedari është i dëmtuar ose i prerë. Çfarë u lexua tregohet gjithsesi.

Një skedar i madh lexohet nën një kuti *Po lexohet skedari*, të cilën `Esc` e anulon. Vetëm skedarët në disk lexohen
kështu; në një njësi tjetër `F3` tregon bajtet.

Menyja e klikimit të djathtë të një paneli (nën *Shtojcat*) ka *Informacion binar* mbi një skedar të ekzekutueshëm ose
një bibliotekë, që e hap pemën edhe kur `F3` është caktuar të tregojë bajtet.

## Cilësimet

`Opsione > Cilësimet > Binarët`:

| Cilësimi | Çfarë bën |
|---|---|
| *F3 hap informacionin e një ekzekutueshmi* | Kur është çaktivizuar, `F3` tregon bajtet e një binari siç bën me çdo skedar; menyja e klikimit të djathtë (nën *Shtojcat*) e hap ende pemën |
| *Vargu më i shkurtër* | Numri më i vogël i shenjave radhazi që llogaritet si varg (fillimisht 6) |
| *Maksimumi i vargjeve të listuara* | Numri më i madh i vargjeve që mban pema (fillimisht 50000); 0 nuk liston asnjë dhe lexon më shpejt |
