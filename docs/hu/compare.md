# Összehasonlítás

## Könyvtárak összehasonlítása

A *Panel > Könyvtárak összehasonlítása* név szerint veti össze a két panel fájljait.

![A Könyvtárak összehasonlítása párbeszédablak: mit hasonlítson össze, és mi legyen az eltérő fájlokkal](shots/compare-directories.svg)

- A *Méret összevetése*, az *Idő összevetése*, az *Attr. összevetése* és a *Tartalom összevetése* választja ki, mitől
  számít két azonos nevű fájl azonosnak. Csak a *Tartalom összevetése* olvassa be a fájlokat, és tovább tart.
- A *Kijelölés* mindkét panelen megjelöli azokat a fájlokat, amelyeknek nincs párjuk a másikban. A jelölt fájlok
  átmásolása naprakésszé teszi a másik könyvtárat.
- A *Jelölés törlése* ehelyett eltávolítja a jelölést ezekről a fájlokról.
- Az *Ablak, rekurzívan* a könyvtárakat a bennük lévő mindennel együtt hasonlítja össze, és megnyitja a
  Szinkronizálás ablakot.

## Szinkronizálás

A Szinkronizálás ablak minden olyan fájlt felsorol, amely csak az egyik oldalon van, vagy eltér; a bal panel
könyvtára van bal oldalon. Minden sorhoz tartozik egy művelet: másolás jobbra, másolás balra, törlés vagy kihagyás. Az
ablak javasol egyet, a *Szinkronizálás* menü pedig módosítja a kurzor alatti sorra vagy egyszerre az összes sorra.

![A Szinkronizálás ablak: három eltérő fájl, mindegyik azzal az iránnyal, amerre másolódna, valamint a méretek és dátumok mindkét oldalon](shots/synchronize.svg)

- A *Szinkronizálás*, `F5`, rákérdezés után végrehajtja a műveleteket.
- A *Fájlok összevetése*, `Enter` vagy `F3`, egymás mellett mutatja a sor két fájlját.
- Az *Új összehasonlítás*, `Ctrl+R`, újra beolvassa mindkét könyvtárat.
- A *Csak a bal mutatása*, a *Csak a jobb mutatása*, az *Eltérők mutatása* és az *Azonosak mutatása* választja ki,
  mely sorok szerepeljenek a listában.
- A *Fanézet*, `Ctrl+T`, könyvtárfaként sorolja fel a sorokat.
- A *Beállítások* megadja, hogyan történjen a fájlok összehasonlítása, valamint egy
  [fájlmaszkot](panels.md#fájlmaszkok) arra, mely fájlokat vegye figyelembe.

### Beállítások

A Szinkronizálás ablak *Beállítások* menüpontja adja meg, mit és hogyan hasonlítson össze. Az *OK* újra
összehasonlítja mindkét könyvtárat.

- A *Maszk* kiválasztja a figyelembe vett fájlokat; üresen mindent összehasonlít. A mintákat `;` választja el. Egy
  minta előtti `-` kihagyja a fájljait, egy minta utáni `/` pedig könyvtárakat jelent: `*.py;-.git/`.
- *Az idők azonosak* megadja, milyen közel kell lennie két időnek: *Pontosan, másodpercre*, *2 másodpercen belül
  (FAT)* vagy *Egy percen belül (FTP)*.
- A *Vagy pontosan egy óra eltérés* a pontosan egy óra különbségű időket is azonosnak veszi, amit a nyári időszámítás
  váltása okoz egy FAT-lemezen.
- Az *Aszimmetrikus: a jobb a bal másolata lesz* azt javasolja, hogy törlődjön, ami csak a jobb oldalon van, és minden
  eltérő fájl jobbra másolódjon, akármelyik az újabb.

## Fájlok összehasonlítása

A *Fájl > Fájlok összevetése* egymás mellett mutat két fájlt, megjelölve a különbségeiket. Az aktív panel két jelölt
fájlját veszi. Ha nincs jelölt fájl, a kurzor alatti fájlt és a másik panel azonos nevű fájlját veszi, vagy ha ilyen
nevű nincs, a másik panel kurzora alatti fájlt.

![Egy fájl két változata egymás mellett, a módosított és hozzáadott sorok megjelölve](shots/compare-files.svg)
