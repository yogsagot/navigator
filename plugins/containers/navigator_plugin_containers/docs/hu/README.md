# Konténerek és Android

A Konténerek és Android bővítmény egy panelen nyitja meg egy futó Docker- vagy Podman-konténer belsejének, illetve egy Android-telefonnak vagy -táblagépnek a fájljait: böngészheti, megtekintheti és szerkesztheti őket, és az `F5` billentyűvel fájlokat másolhat be és ki. Ott egy héjat is nyit. Minden lépés egy parancsot futtat: `docker exec`, `podman exec` vagy `adb shell`, ezért a parancsnak telepítve kell lennie. Az a bejegyzés, amelynek a parancsa hiányzik, szürke, és az elemleírása megmondja, mit kell telepíteni.

## Konténer vagy eszköz megnyitása

Az `Eszközök > Kapcsolat > Docker-konténer...`, a *Podman-konténer...* vagy az *Android-eszköz (adb)...* (az `Alt+F1`/`Alt+F2` listájában a *Kapcsolat* alatt is) a többi protokolléhoz hasonló kapcsolatkezelőt nyit meg. A mentett kapcsolatai alatt felsorolja, ami most ott van: a futó konténereket a képfájljaikkal, vagy a csatlakoztatott eszközöket a típusukkal. Válasszon egyet, és nyomja meg a *Csatlakozás* gombot. A `Ctrl+R` újraolvassa a listát, az *Új* pedig mentett kapcsolatként megtartja a kiválasztottat.

| Sor | Mi ez |
|---|---|
| *Konténer* | A konténer neve vagy azonosítója (ID) |
| *Felhasználó* | Kinek a nevében fusson a konténeren belül (`exec -u`). Üresen a konténer saját felhasználója |
| *Sorozatszám* | Az eszköz sorozatszáma, ahogy az `adb devices` listázza. Hálózaton lévő eszköznél a portja is benne van |
| *Könyvtár* | Hol indul a panel. Üresen a konténer munkakönyvtára, eszközön pedig a `/sdcard` |

A parancssorból: `nav docker://web/srv`, `nav podman://box/` vagy `nav adb://R58M123ABC/sdcard/DCIM`.

Az eszközön be kell kapcsolni az USB-hibakeresést, és engedélyezni kell ehhez a számítógéphez. Az az eszköz, amely ezt még nem engedélyezte, *unauthorized* állapotban jelenik meg; engedélyezze az eszközön, majd próbálja újra.

## Mi működik

A megtekintés, a szerkesztés, a be- és kimásolás, a könyvtárak létrehozása, az átnevezés, a törlés, az attribútumok és a hivatkozások mind működnek, akárcsak egy kiszolgálón. Egy konténernek egy héjra (`sh`) és a szokásos eszközökre (`ls`, `stat`, `cat`) van szüksége ahhoz, hogy a fájljai olvashatók legyenek; az ezek nélkül épített konténer nem nyitható meg, és ezt a Navigator jelzi. Ha egy konténer leáll, miközben látható, a kapcsolat bezárul, és a panel visszatér a lemezre.

## Héj a konténerben vagy az eszközön

Az `Eszközök > Távoli héj > Docker-konténer...`, a *Podman-konténer...* vagy az *Android-eszköz (adb)...* ugyanabban a kapcsolatkezelőben választ ki egy helyet, és ott egy ablakban héjat nyit: `docker exec -it` a felhasználó bejelentkezési héjával, vagy `adb shell`, a kiválasztott könyvtárban. Az ablak bezárul, amikor a héj véget ér, és nyitva marad, ha maga a parancs nem sikerült, hogy elolvashassa, miért.
