# FTP

Az FTP bővítmény egy panelen nyitja meg egy FTP- vagy FTPS-kiszolgáló fájljait: böngészheti őket, megtekintheti és szerkesztheti a fájlokat, és az `F5` billentyűvel be- és kimásolhatja őket. Semmit sem kell hozzá telepíteni: az FTP a Python része.

## Kiszolgáló megnyitása

Az `Eszközök > Kapcsolat > FTP...` (vagy az `Alt+F1`/`Alt+F2` listájában a *Kapcsolat* alatti *FTP*) a többi protokolléhoz hasonló kapcsolatkezelőt nyit meg (lásd a Súgó *Kapcsolatok* oldalát), egy további sorral:

- *Titkosítás TLS-sel (FTPS)*: bejelölve a munkamenet és az adatok TLS-en át mennek (`ftps://`); bejelöletlenül
  sima FTP (`ftp://`). Egy új kapcsolat bejelöletlenül indul.

Ha a *Felhasználó* üresen marad, névtelenül (anonymous) jelentkezik be. Jelszót akkor kér, amikor a kiszolgáló kíván egyet, és az asztal kulcstartójában megőrizhető.

A parancssorból: `nav ftp://user@host/dir` vagy `nav ftps://host/`.

## Mi működik

A listázás, a megtekintés, a szerkesztés, a be- és kimásolás, a könyvtárak létrehozása, az átnevezés, a törlés és a jogosultságok módosítása ugyanúgy működik, mint a lemezen. Az a kiszolgáló, amely `MLSD` paranccsal listázza a fájljait, azok pontos idejét adja meg; egy régebbi kiszolgáló `LIST` válaszát a lehető legjobban olvassa be. A kiszolgáló által bontott kapcsolatot újra felépíti.
