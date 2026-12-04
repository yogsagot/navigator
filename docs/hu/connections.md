# Kapcsolatok

Hogyan kerül egy panel egy kiszolgálóra, és hogyan őrződnek meg a használt kapcsolatok. Hogy az egyes helyfajták mik,
és milyen más módokon érhetők el, azt a [Helyek a lemezen kívül](drives.md) oldal írja le.

## A kapcsolatkezelő

Az *Eszközök > Kapcsolat* minden menüpontja, például az *SSH (SFTP)* (`Alt+F11`), bal oldalon az adott protokollhoz
megőrzött kapcsolatokat, jobb oldalon pedig egy kapcsolat sorait nyitja meg.

![Az SSH-kapcsolat párbeszédablak: bal oldalon három mentett kapcsolat, jobb oldalon az első neve, gazdagépe, felhasználója, portja és könyvtára](shots/link-manager.svg)

- A párbeszédablak üres sorokkal nyílik meg. Töltse ki őket, és nyomja meg a *Csatlakozás* gombot egy nem megőrzött
  kapcsolathoz.
- Válasszon egy kapcsolatot a *Mentettek* alatt, hogy a sorokba kerüljön. Dupla kattintás csatlakozik hozzá.
- Az *Új* megőrzött kapcsolatot hoz létre egy átírható néven. A *Mentés* megőrzi, amit módosított; a módosított
  kapcsolatot `*` jelöli, és elhagyásakor rákérdez a mentésre. A *Törlés* eltávolítja a kapcsolatot.
- A *Csatlakozás* oda küldi az aktív panelt. Az *Eszközök > Távoli héj* menüből ehelyett egy héjat nyit egy ablakban.

A sorok [egy kapcsolat](#egy-kapcsolat) sorai. Mindegyik emlékszik arra, amit korábban tartalmazott; a sorban a `Down`
megnyitja az előzményeit.

Az SSH-kezelőben még három van:

- Az *ssh-opciók* a `ssh` programnak adódnak át, amikor távoli héj nyílik.
- A *Továbbítások* a kapcsolat [porttovábbításait](#porttovábbítások) állítja be.
- A *Kulcs másolása* az egyik nyilvános kulcsát a kiszolgálóra teszi, hogy a későbbi kapcsolatokhoz ne kelljen jelszó.

Az rclone-kezelő *Beállítás* gombja a `rclone config` parancsot futtatja a távoli helyek beállításához.

## Egy kapcsolat

![A kitöltött SSH-kapcsolat párbeszédablak: gazdagép, felhasználó, port, könyvtár és név, valamint a Mentés a kapcsolatlistába](shots/connect.svg)

| Sor | Mi az |
|---|---|
| *Gazdagép* | A kiszolgáló neve vagy címe. SSH esetén a `~/.ssh/config` egy `Host` neve is működik, és amit a fájl megad, kitölti az üresen hagyott felhasználót és portot |
| *Felhasználó* | A felhasználó, akiként csatlakozik |
| *Port* | A port, ha nem a protokoll szokásos portja |
| *Könyvtár* | Ahol a panel a kiszolgálón kezd |
| *Név* | A név, amelyen a kapcsolat megőrződik |

A sorok protokollonként kissé eltérnek: egy FTP-kapcsolatnak van *Titkosítás TLS-sel* beállítása, amely FTPS-sé
teszi, egy GVfs/KIO-helynek pedig csak *Név* és *URI* sora van.

A *Mentés a kapcsolatlistába* a nevén menti a kapcsolatot, hogy egy lépésben újra csatlakozhasson.

## Jelszavak és jelmondatok

Egy kiszolgáló jelszavát vagy egy privát kulcs jelmondatát akkor kéri, amikor a kapcsolatnak szüksége van rá. A
*Mentés a kulcstartóba* megjegyzi az asztal kulcstartójában, hogy ne kérje újra. Csak ott látható, ahol van
kulcstartó, amelyben tárolható.

## Ismeretlen gazdagépkulcs

Amikor először csatlakozik egy SSH-kiszolgálóhoz, annak gazdagépkulcsa nincs a `~/.ssh/known_hosts` fájlban, és a
program megkérdezi, folytassa-e, ahogyan az `ssh` is kérdezi.

![Az Ismeretlen SSH-gazdagép kérdés: a gazdagép, kulcsának típusa és ujjlenyomata, valamint az Elfogadás, Mentés és Mégse gombok](shots/host-key.svg)

- Az *Elfogadás* csak erre a kapcsolatra fogadja el a kulcsot.
- A *Mentés* a `~/.ssh/known_hosts` fájlba is beírja, így többé nem kérdez rá.
- A *Mégse* nem csatlakozik.

Elfogadás előtt vesse össze a látható ujjlenyomatot azzal, amelyet a kiszolgáló rendszergazdájától kapott.

## Porttovábbítások

Az SSH-kezelő *Továbbítások* gombja egy kapcsolat porttovábbításait sorolja fel. A *Hozzáadás*, a *Szerk.* és a
*Törlés* módosítja a listát, amely mentéskor a kapcsolattal együtt megőrződik.

![A Porttovábbítások párbeszédablak: két helyi, egy távoli és egy dinamikus SOCKS-továbbítás, a Hozzáadás, Szerkesztés és Törlés gombokkal](shots/port-forwards.svg)

| Fajta | Amit tesz |
|---|---|
| *Helyi (-L)* | Egy port ezen a gépen a célhoz vezet, amelyet a kiszolgálóról ér el |
| *Távoli (-R)* | Egy port a kiszolgálón a célhoz vezet, amelyet erről a gépről ér el |
| *Dinamikus, SOCKS (-D)* | Egy port ezen a gépen SOCKS-proxy a kiszolgálón át |

A *Figyelő cím* és a *Figyelő port* az a végpont, amely a kapcsolatokra vár, a *Célgazdagép* és a *Célport* pedig
az, ahová továbbítódnak. A dinamikus továbbításnak nincs célja.

## Mentett kapcsolatok

Az *Eszközök > Mentett kapcsolatok* minden protokoll megőrzött kapcsolatait egy párbeszédablakban sorolja fel. A
*Csatlakozás* megnyitja a kurzor alattit, a *Szerk.* módosítja, a *Hozzáadás* újat hoz létre, a *Törlés* pedig
eltávolítja. A változtatások akkor őrződnek meg, ha az *OK* gombbal lép ki.

![A Mentett kapcsolatok párbeszédablak: öt kapcsolat SFTP-n, FTP-n, SMB-n és S3-on át, mindegyik a nevével, protokolljával és kiszolgálójával](shots/saved-links.svg)

Az *Eszközök > Bontás*, `Alt+H`, bezár egy kapcsolatot; az azt mutató panel visszatér a lemezre.
