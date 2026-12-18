# rclone

Az rclone bővítmény egy panelen nyit meg bármilyen távoli tárolót, amelyet az `rclone` ismer: Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, egy WebDAV-kiszolgáló és még mintegy hetven másik. Böngészheti őket, megtekintheti és szerkesztheti a fájlokat, és az `F5` billentyűvel be- és kimásolhatja őket. Az `rclone` parancsra van szüksége; nélküle a menüpontja szürkén jelenik meg.

## Távoli tároló megnyitása

Az `Eszközök > Kapcsolat > rclone távoli...` (vagy az `Alt+F1`/`Alt+F2` listájában a *Kapcsolat* alatti *rclone távoli*) a többi protokolléhoz hasonló kapcsolatkezelőt nyit meg (lásd a Súgó *Kapcsolatok* oldalát). A mentett kapcsolatai alatt felsorol minden távoli tárolót, amelyet az `rclone config` beállított, a fajtájával együtt; válasszon egyet, és nyomja meg a *Csatlakozás* gombot. A `Ctrl+R` újraolvassa a listát.

- A *Távoli* a távoli tároló neve, pontosan úgy, ahogy az `rclone config` elnevezte.
- A *Könyvtár* az a hely, ahol a panel indul; üresen a távoli tároló gyökere.
- A *Beállítás...* egy ablakban futtatja az `rclone config` parancsot távoli tárolók beállítására, módosítására vagy
  eltávolítására.

A titkosítva tárolt rclone-konfiguráció egyszer kéri a jelszavát, és az az asztal kulcstartójában megőrizhető.

A parancssorból: `nav rclone://REMOTE/dir`.

## Mi működik

A listázás, a megtekintés, a szerkesztés, a be- és kimásolás, a könyvtárak létrehozása, az átnevezés és a törlés ugyanúgy működik, mint a lemezen, amennyire a szolgáltatás engedi: az olyan távoli tárolón, amely nem tud könyvtárat átnevezni, a könyvtár átmásolódik, az eredeti pedig törlődik.
