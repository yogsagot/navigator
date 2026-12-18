# SMB (Windows-megosztás)

Az SMB bővítmény egy panelen nyitja meg egy Windows- vagy Samba-megosztás fájljait: böngészheti őket, megtekintheti és szerkesztheti a fájlokat, és az `F5` billentyűvel be- és kimásolhatja őket. Az `smbprotocol` Python-csomagra van szüksége, amelyet a bővítmény telepítése magával hoz.

## Megosztás megnyitása

Az `Eszközök > Kapcsolat > SMB (Windows-megosztás)...` (vagy az `Alt+F1`/`Alt+F2` listájában a *Kapcsolat* alatti *SMB*) a többi protokolléhoz hasonló kapcsolatkezelőt nyit meg (lásd a Súgó *Kapcsolatok* oldalát). A *Megosztás/kvt.* sor első neve a megosztás, az utána következő rész pedig egy könyvtár azon belül: `public/docs`. Ha a sor üresen marad, a panel a kiszolgáló megosztásait listázza.

Jelszót akkor kér, amikor a kiszolgáló kíván egyet, és az asztal kulcstartójában megőrizhető. *Felhasználó* nélkül a Navigator vendégként csatlakozik, vagy egy már meglévő Kerberos-jeggyel.

A parancssorból: `nav smb://user@server/share/dir`.

## Mi működik

A listázás, a megtekintés, a szerkesztés, a be- és kimásolás, a könyvtárak létrehozása, az átnevezés és a törlés ugyanúgy működik, mint a lemezen. A Windows-jogosultságokat nem jeleníti meg és nem módosítja.
