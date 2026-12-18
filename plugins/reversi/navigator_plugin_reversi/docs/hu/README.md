# Reversi

Táblás játék két fél, a sötét és a világos számára. Játsszon a számítógép ellen, vagy egy másik ember ellen
ugyanannál a billentyűzetnél. Válassza a `≡ > Játékok > Reversi` menüpontot.

## A szabályok

Minden lépés egy saját színű korongot tesz egy üres mezőre úgy, hogy az a másik fél korongjainak egy egyenes sorát
(vízszinteset, függőlegeset vagy átlósat) bezárja maga és egy másik saját korong közé. Minden bezárt korong átfordul
az Ön színére. A sötét kezd. Az a fél, amelynek nincs lépése, passzol; ha egyik fél sem tud lépni, a játszma véget ér,
és az a fél nyer, amelyiknek több korongja van.

## Játék

Azokat a mezőket, ahová léphet, egy kis pont jelöli.

| Billentyű | Mit csinál |
|---|---|
| Nyilak | Mozgatják a kurzort |
| `Enter`, `Space` | Lép a kurzor alatti mezőre |
| `Ctrl+Z`, `Alt+Backspace` | Visszavonás: a számítógép ellen az Ön utolsó lépéséig |
| `F2` | Új játék |
| `F4` | Az Ön eredményei a számítógép ellen |
| `F5` | Beállítások |
| `Esc` | Bezárja az ablakot |

Egy mezőre kattintva oda lép. A két fél korongjainak száma a tábla fölött látható. Alatta az ablak kiírja, ki
következik, melyik mezőre lépett a számítógép, mikor passzol egy fél, és ki nyert. A számítógép utolsó lépése más
színű alapon látszik.

## Eredmények

A számítógép ellen megnyert, elveszített és döntetlen játszmák tudásszintenként tárolódnak.

## Beállítások

| Beállítás | Mit csinál |
|---|---|
| Ellenfél | A számítógép, vagy egy másik ember (felváltva játszanak a billentyűzetnél) |
| Tudásszint | Könnyű (egy lépést néz előre, és nem mindig talál), Normál (három lépést előre), Erős (lépésenként legfeljebb egy másodpercig gondolkodik, olyan messzire előre, ameddig eljut) |
| Ön játszik | Sötét, amely kezd, vagy Világos |

Az OK új játékot kezd. A `navigator.ini` fájlban, a `[plugin_reversi]` alatt tárolódnak.
