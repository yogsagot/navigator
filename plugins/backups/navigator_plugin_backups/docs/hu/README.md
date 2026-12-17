# Biztonsági mentések

A backups bővítmény [restic](https://restic.net)- és [BorgBackup](https://www.borgbackup.org)-tárolókat nyit meg egy
panelen. Egy tároló pillanatképei könyvtárakként jelennek meg, és mindegyikben az van, amit elmentett. Az `F3` úgy
jelenít meg egy fájlt, ahogy akkor volt, az `F5` pedig fájlokat és könyvtárakat másol ki a másik panelre: csak azt
állíthatja vissza, amire szüksége van, az egész pillanatkép visszaállítása nélkül. Innen semmi sem módosítható egy
tárolóban.

A bővítmény maga futtatja a `restic` vagy a `borg` parancsot, ezért amelyiket használja, annak telepítve kell lennie. Ha
egy parancs hiányzik, a menüpontja szürke, és megmondja, mit kell telepíteni.

## Tároló megnyitása

- Az `Eszközök > Kapcsolat > restic-tároló...` vagy a `borg-tároló...`, illetve ugyanezek a tételek a *Kapcsolat*
  alatt az `Alt+F1`/`Alt+F2` listájában. Úgy írja be a tárolót, ahogy az eszköznek adná meg: egy könyvtárat, például
  `/srv/backup`, vagy egy távolit, például `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` vagy
  `ssh://ann@nas/./borg`.
- Egy tároló könyvtárán egy panelen a jobb gombos menü *Bővítmények > Megnyitás biztonsági mentés tárolójaként*
  pontja.

Az `Alt+H` (Bontás) bezárja, ahogy bármely kapcsolatot.

## Mi látható

| Hol | Mi |
|---|---|
| A gyökér | restic: minden pillanatkép, a készítése idejéről és rövid azonosítójáról elnevezve (`2026-12-08_101500_ab12cd34`). borg: minden archívum a saját nevén |
| Egy pillanatképen belül | Az általa mentett fájlok és könyvtárak, méretükkel, időpontjaikkal és jogosultságaikkal; a hivatkozások azt mutatják, hová mutattak |

A restic egyszerre egy könyvtárat listáz, így még egy hatalmas pillanatkép is gyorsan megnyílik. A borg egy archívumot
csak egészben tud listázni, ezért egy borg-archívumba lépés először beolvassa az összes fájlnevét (egyszer: a lista
megmarad). Egy nagy archívum eltarthat egy ideig.

Az `F3` először a teljes fájlt tölti le, mert egyik eszköz sem tudja egy fájlnak csak egy részét olvasni.

## Jelszavak

Ha a tároló titkosított, a Navigator bekéri a jelszavát (a borg jelmondatnak hívja), és a *Mentés a kulcstartóba* az
asztal kulcstartójában őrzi meg. Az eszközhöz a környezetén keresztül jut el (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`),
soha nem olyan parancssorban, amelyet más programok láthatnak.

Ha a környezete már megadja az eszköznek a jelszót (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` és hasonlók), semmit sem kérdez.

A bővítmény zárolás nélkül olvassa a restic-tárolókat (`--no-lock`), így böngészni tud bennük, miközben egy mentés fut.
A borghoz az 1.x parancssora használatos.
