# Bináris fájlok

A binaries bővítmény megmutatja, mi egy futtatható fájl vagy egy könyvtár. Az `F3` egy ilyen fájlon faként nyitja
meg, ahogyan az `F3` egy JSON-fájl adatait is mutatja: egy ágat az `Enter` vagy a `Right` billentyűvel nyithat ki, az
`F7` billentyűvel kereshet, egy értéket a `Ctrl+Shift+C` billentyűkkel másolhat. A `Shift+F3` a fájl bájtjaira vált,
az `Alt+F3` pedig eleve a bájtokat mutatja.

A fájlt az első bájtjai alapján ismeri fel, nem a neve alapján, így a kiterjesztés nélküli program is megnyílik:

| Fajta | Honnan származik |
|---|---|
| ELF | Linux, a BSD-k és a legtöbb más Unix-rendszer: programok, `.so` könyvtárak, `.o` objektumok, kernelmodulok |
| PE | Windows és EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS és iOS, beleértve a több architektúrát tartalmazó univerzális fájlokat is |

## Mit tartalmaz a fa

- **Fájl**: az útvonal, a méret és a fajta.
- **Fejléc**: 32 vagy 64 bites, a bájtsorrend, a processzor, a típus (program, könyvtár, objektum), a belépési pont.
  ELF esetén a programértelmező (a dinamikus linker) is.
- **Programfejlécek**, **Szakaszok** (ELF, PE), **Betöltési parancsok** és **Szegmensek** (Mach-O): hol van az egyes
  részek helye a fájlban és a memóriában.
- **Dinamikus** (ELF): a szükséges könyvtárak, a saját soname és a futtatási útvonalak.
- **Szükséges könyvtárak**: minden könyvtár, amelyet betölt, és hogy hol találná meg ezen a számítógépen, vagy *nem
  található*. ELF esetén ez az, amit a dinamikus linker tenne: a futtatási útvonalak, az `LD_LIBRARY_PATH`, az
  `/etc/ld.so.cache` és az alapértelmezett könyvtárak, és csak azonos processzorú és méretű könyvtárat fogad el.
  **Minden betöltött könyvtár** a könyvtárak saját igényeit is követi, ahogy az `ldd`, anélkül hogy bármit futtatna.
  Windows-fájlnál csak a fájl saját könyvtárában keres.
- **Szimbólumok**, **Dinamikus szimbólumok** (ELF, Mach-O), **Importok** és **Exportok** (PE): minden név, a fajtája
  és a címe, vagy *nem definiált*, ha egy másik könyvtár biztosítja.
- **Karakterláncok**: az olvasható szöveg összefüggő szakaszai a fájlban, ahogy a `strings` megtalálja őket,
  mindegyik a saját eltolása alatt.
- **Problémák**: ami nem volt olvasható, ha a fájl sérült vagy csonka. Ami olvasható volt, az így is megjelenik.

Egy nagy fájlt egy *Fájl olvasása* ablak alatt olvas be, amelyet az `Esc` megszakít. Csak a lemezen lévő fájlokat
olvassa így; más meghajtón az `F3` a bájtokat mutatja.

Egy panel jobb gombos menüjében (a *Bővítmények* alatt) futtatható fájlon vagy könyvtáron ott a *Bináris adatok*,
amely akkor is a fát nyitja meg, ha az `F3` a bájtok mutatására van beállítva.

## Beállítások

`Beállítások > Paraméterek > Bináris fájlok`:

| Beállítás | Mit csinál |
|---|---|
| *Az F3 a futtatható fájl adatait nyitja meg* | Kikapcsolva az `F3` a bináris fájl bájtjait mutatja, ahogy bármely más fájlét; a jobb gombos menü (a *Bővítmények* alatt) továbbra is megnyitja a fát |
| *Legrövidebb karakterlánc* | Az egymást követő karakterek legkisebb száma, amely karakterláncnak számít (kezdetben 6) |
| *Felsorolt karakterláncok legfeljebb* | A fában tartott karakterláncok legnagyobb száma (kezdetben 50000); a 0 egyet sem listáz, és gyorsabban olvas |
