# Titkosítás

A *Fájl > Kódolás > Titkosítás* GnuPG-vel (`gpg`) vagy `age`-dzsel titkosít és fejt vissza fájlokat. A nem telepített
program szürke.

![A Fájlok titkosítása párbeszédablak: a program, egy jelmondat vagy a címzettek kulcsai, és két beállítás](shots/encryption.svg)

A *Titkosítás* a jelölt fájlokon és a jelölt könyvtárakban lévő mindenen dolgozik. Minden fájl önmaga mellé íródik
`NAME.gpg` vagy `NAME.age` néven.

- A *Program* lehet *GnuPG (gpg)* vagy *age*.
- A *Módszer* lehet *Jelmondat*, amelyet kétszer kell beírni, vagy *Címzettek kulcsai*. A címzetteket szóköz választja
  el: gpg esetén kulcsazonosítók vagy ujjlenyomatok, age esetén kulcsok vagy kulcsfájlok. A *Kulcsok* a gpg kulcsai
  közül választ.
- Az *ASCII armor* szövegként írja ki a titkosított fájlokat; a gpg ezeket `NAME.asc` néven menti.
- Az *Eredetik törlése* minden fájlt eltávolít, amint titkosított másolata elkészült.

A *Visszafejtés* a jelölt titkosított fájlokon vagy a kurzor alatti fájlon dolgozik, és mindegyiket önmaga mellé írja
vissza, a végződés nélküli néven. Jelmondatot csak akkor kér, ha egy fájlnak szüksége van rá, és egyszer, mindegyikre.
