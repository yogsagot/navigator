# Fotók

A photos bővítmény megmutatja a panelekben, mit mond egy kép EXIF-adata, átnevezi a képeket aszerint, hogy mikor
készültek, és egyszerre sok képet alakít át. A Pillow, a Python képkezelő könyvtára szükséges hozzá
(`pip install Pillow`); nélküle a parancsok szürkék, és ezt jelzik is.

## A panelekben

Az *Oszlopok beállítása* ablak (`Alt+K`) a részletes nézethez három oszlopot kínál, kezdetben mindegyik kikapcsolva:

| Oszlop | Mit mutat |
|---|---|
| *Készült* | Mikor készült a kép, ahogy a fényképező rögzítette |
| *Kamera* | A fényképező gyártója és típusa |
| *Képpont* | A kép szélessége és magassága, ahogy látszik (az elforgatottként rögzített kép elforgatva jelenik meg) |

Az `Alt+B` (sorrend) kínálja a *felvétel dátuma szerint* rendezést: a képek a legrégebbitől kezdve, utánuk azok a
fájlok, amelyek nem árulják el, mikor készültek.

A képeket csak akkor olvassa be, ha ezen oszlopok egyike látható, vagy a panel felvétel dátuma szerint van rendezve,
így a bővítmény semmibe sem kerül egy olyan könyvtárban, ahol nem használja őket. A JPEG, TIFF, PNG, WebP és (a Pillow
hozzájuk való bővítményeivel) a HEIC és AVIF képeket olvassa be.

## Átnevezés felvétel dátuma szerint

Jelölje ki a képeket, és válassza az `Eszközök > Bővítmények > Fotók (EXIF) > Átnevezés felvétel dátuma szerint...`
pontot, vagy ugyanezt a tételt egy kép jobb gombos menüjében (a *Bővítmények* alatt). Ez megnyitja a csoportos
átnevezés ablakát (`Alt+A`), ahol minden kép felvételi dátuma a kép ideje, a névmaszk pedig `[Y]-[M]-[D]_[h][m][s]`,
így az `IMG_4021.jpg` neve `2026-07-14_183302.jpg` lesz. Az ablak minden szolgáltatása elérhető: a maszk módosítása
(`[Y][M][D]_[C:3]`, `[N]_[Y]`...), minden új név megtekintése, mielőtt bármi átnevezésre kerülne, és az átnevezés
visszavonása a `Ctrl+Z` billentyűvel. Ha egy kép nem árulja el, mikor készült, a fájlja idejét használja.

A maszk, amellyel itt kezdett, nem lesz az ablak saját maszkja: a következő `Alt+A` attól indul, amit ott legutóbb
használt.

## Képek átalakítása

Jelölje ki a képeket, és válassza az `Eszközök > Bővítmények > Fotók (EXIF) > Képek átalakítása...` pontot:

| Lehetőség | Mit csinál |
|---|---|
| *Felállítás* | Minden képet úgy fordít el, ahogy a fényképező szerint tartották, így mindenhol a helyes állásban látszik |
| *Kicsinyítés* | Kicsinyíti azt a képet, amelynek a leghosszabb oldala nagyobb a megadott képpontszámnál; a kisebbet változatlanul hagyja |
| *Metaadatok eltávolítása* | Elhagyja az EXIF-et (fényképező, beállítások, a felvétel helye) és a színprofilt. Tegye ezt meg, mielőtt képeket oszt meg |
| *Fájlidők megőrzése* | Az új fájlok megtartják az eredetiek módosítási idejét |
| *Fájlformátum* | JPEG, PNG, WebP vagy TIFF formátumban ment, vagy mindegyiket a saját formátumában |
| *Minőség* | JPEG-hez és WebP-hez: a 95 alig különböztethető meg az eredetitől, a kisebb érték kisebb fájlt ad |
| *Írás* | Az eredetiek fölé, vagy új fájlokba, amelyek nevéhez hozzáadódik az utótag (`photo_edited.jpg`) |

Egy JPEG újbóli mentése minden alkalommal kicsit ront a minőségen, bármit választ is. Más formátumba alakításkor új
fájl készül (`photo.png`), az eredeti megmarad. Minden kép vagy egészben íródik ki, vagy egyáltalán nem: amelyik nem
sikerül, az a végén a listában szerepel, a többi elkészül.
