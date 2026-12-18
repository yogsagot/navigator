# Zene

A music bővítmény beolvassa a dalok címkéit – MP3, FLAC, Ogg, Opus, M4A és más formátumokban –, megmutatja őket a
panelekben, átnevezi szerintük a dalokat, és szerkeszti őket.

## A panelekben

Az *Oszlopok beállítása* ablak (`Alt+K`) a részletes nézethez kínálja az *Előadó*, *Album*, *Cím*, *Szám* (`3/12`) és
*Hossz* (`3:45`) oszlopot, kezdetben mindegyik kikapcsolva. Az `Alt+B` (sorrend) kínálja az *album és szám szerint*
rendezést: albumelőadó, album, lemez és szám szerint, ahogy az album lejátszódik.

A dalokat csak akkor olvassa be, ha ezen oszlopok egyike látható, vagy a panel album szerint van rendezve, így egy
könyvtár, ahol nem használja őket, semmibe sem kerül.

## Átnevezés címkék szerint

Jelöljön ki dalokat, és válassza az `Eszközök > Bővítmények > Zenecímkék > Átnevezés címkék szerint...` pontot (a
`Fájl > Átnevezési eszközök` menüben is megvan). Ez megnyitja a csoportos átnevezés ablakát (`Alt+A`), ahol minden dal
címkéi a névmaszk mezői, kezdetben `[F:track] - [F:title]`: a `track01.mp3` neve `01 - Hells Bells.mp3` lesz.
Módosítsa a maszkot tetszése szerint:

| Mező | Mit illeszt be |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Az előadót, az album előadóját |
| `[F:album]`, `[F:title]`, `[F:genre]` | Az albumot, a dal címét, a műfaját |
| `[F:track]`, `[F:disc]` | A szám sorszámát két számjegyen (`03`); a lemez számát |
| `[F:year]` | Az évet |

A címkében lévő `/` (`AC/DC`) `_` lesz, és ha egy dalnak nincs meg egy címkéje, az a mező üresen marad. Az ablak
minden szolgáltatása elérhető: minden új név előnézete, az ellenőrzések és a `Ctrl+Z`.

## Címkék szerkesztése

Az `Eszközök > Bővítmények > Zenecímkék > Címkék szerkesztése...`, vagy egy dal jobb gombos menüjében (a *Bővítmények*
alatt) a *Zene: címkék szerkesztése...* megmutatja a címet, az előadót, az albumot, az album előadóját, az évet, a
számot, a lemezt és a műfajt. Ha több dal van kijelölve, egy mező azt mutatja, ami mindegyikben közös, és üres, ahol
eltérnek: csak a módosított mezők íródnak ki, minden kijelölt dalba. Ha kiürít egy mezőt, amely mindegyikben megvolt,
az a címke törlődik.

A dalok írása külön szálon történik, sok dal esetén folyamatjelző ablakkal. A `Fájl > Visszavonás` (`Ctrl+Z`)
visszaállítja a régi címkéket.

A bővítményhez a `mutagen` Python-csomag szükséges; nélküle a parancsok szürkék, és ezt jelzik is.
