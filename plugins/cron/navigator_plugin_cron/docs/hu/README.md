# Cron

A cron bővítmény egyetlen ablakban mutat meg mindent, ami ezen a számítógépen ütemezés szerint fut: a saját crontabját, a rendszer crontabjait (`/etc/crontab` és `/etc/cron.d`), valamint a systemd időzítőit, a rendszerét és a sajátjait is.

## Az ablak

Az `Eszközök > Bővítmények > Cron-feladatok és időzítők...` nyitja meg. Minden sor egy feladat vagy egy időzítő, elöl az, amelyik legközelebb fut:

| Oszlop | Mit mutat |
|---|---|
| *Következő* | Mikor fut legközelebb, az ütemezésből kiszámítva (időzítőnél úgy, ahogy a systemd mondja); `@reboot` az induláskor futó feladatnál |
| *Ütemezés* | A cron-ütemezés (`*/15 * * * *`, `@daily`), vagy *időzítő* |
| *Felhasználó* | Kinek a nevében fut |
| *Forrás* | `crontab` a sajátjainál, a rendszerfájl neve, vagy az időzítő egysége (*(sajátja)* a saját időzítőinél) |
| *Parancs* | Mi fut, vagy a szolgáltatás, amelyet az időzítő elindít |

Egy sor buboréksúgója megmondja, mikor futott utoljára egy időzítő, és hogy egy feladat melyik fájl melyik sorában van. Az a feladat, amely az ütemezése szerint többé nem fut, halványan jelenik meg. A `Ctrl+R` mindent újraolvas.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| `F4`, `Enter` | *Szerk.*: a saját crontabját, vagy azt a rendszerfájlt, amelyben a feladat van, a Navigator szerkesztőjében |
| `Ins` | *Új*: a saját crontabját a szerkesztőben, egy sorral, amely leírja, hogyan kell egy feladatot megírni |
| `F3` | *Napló*: egy időzítő szolgáltatásának naplója, követve a megjelenítőben (a cron a feladatai kimenetét a rendszernaplóba írja, vagy levélben elküldi) |
| `F5` | *Futtatás most*: egy időzítő szolgáltatása most elindul; egy cron-feladat parancsa a parancssorba kerül, hogy elolvassa és lefuttassa |

## A saját crontab szerkesztése

Az `F4` az egyik saját feladatán (vagy az `Ins`) megnyitja a crontabját a szerkesztőben. Amikor menti (`F2`), a `crontab` telepíti, és az ablak újraolvassa. Ha a cron elutasítja -- hiba egy ütemezésben --, megjelenik, amit a cron mondott, és semmi sem változik: javítsa ki a sort, és mentse újra.

A rendszer crontabjai úgy nyílnak meg, ahogy vannak; a mentésükhöz root kell, amit a szerkesztő felkínál (*Rootként*). Az időzítő egy systemd-egység: az `Eszközök > Bővítmények > Szolgáltatások` alatt szerkessze (`F4`).
