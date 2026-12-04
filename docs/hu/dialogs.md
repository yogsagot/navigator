# Párbeszédablakok

A párbeszédablak magánál tartja a billentyűzetet, amíg be nem zárja.

## Billentyűk a párbeszédablakban

| Billentyű | Mit tesz |
|---|---|
| `Tab`, `Shift+Tab` | Ugrás a következő vagy az előző vezérlőre |
| `Alt` és egy kiemelt betű | Ugrás az ilyen betűjű vezérlőre |
| `Enter` | Az alapértelmezett, nyilakkal jelölt gomb megnyomása |
| `Esc` | A párbeszédablak bezárása, semmit sem téve |
| `Space` | Jelölőnégyzet bejelölése vagy választógomb kiválasztása |
| `Down` egy sorban, amely mellett `↓` van | A sor előzményeinek megnyitása |
| `F1` | A párbeszédablak súgójának megjelenítése |

Az előzménylistában az `Enter` átvesz egy bejegyzést, a `Del` pedig elfelejti.

## Fájl kiválasztása

Több parancs ugyanazzal a párbeszédablakkal kér fájlt: egy sorban a név, alatta pedig a vizsgált hely fájljai és
könyvtárai.

![A Fájl megnyitása párbeszédablak: egy sor a névnek, bal oldalon a könyvtárak, jobb oldalon a fájlok](shots/file-dialog.svg)

- A *Név* a fájl neve. Teljes útvonalat is begépelhet. A `*`-ot vagy `?`-et tartalmazó név, illetve egy könyvtár
  neve kiválasztás helyett felsorolja azokat a fájlokat.
- A *Fájlok* az illeszkedő fájlokat sorolja fel. Ott betűket gépelve egy velük kezdődő nevet talál.
- A *Könyvtárak* a könyvtárakat sorolja fel; az `Enter` egy könyvtáron belép.
- Az alsó ablakrész az útvonalat, valamint a kurzor alatti fájl méretét és dátumát mutatja.
- Az *OK*, vagy az `Enter` egy fájlon, kiválasztja azt.

A `Left` és a `Right` a listák és a gombok között mozog.
