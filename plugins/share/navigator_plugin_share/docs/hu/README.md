# Webes megosztás

A webes megosztás bővítmény fájlokat küld egy telefonra, táblagépre vagy másik számítógépre ugyanazon a hálózaton,
kábel, felhő és alkalmazások nélkül: a Navigator egy ideiglenes weboldalon kínálja fel a fájlokat, a másik eszköz
pedig egy QR-kód beolvasásával nyitja meg.

## Megosztás

Jelöljön ki fájlokat (és könyvtárakat), majd válassza az `Eszközök > Bővítmények > Webes megosztás...` menüpontot,
vagy a jobb gombos menüben (a *Bővítmények* alatt) a *Megosztás a hálózaton...* pontot. Megnyílik egy ablak, benne:

- egy QR-kód: olvassa be a telefon kamerájával az oldal megnyitásához;
- a cím, amelyet egy másik számítógép böngészőjébe lehet beírni (a *Cím másolása* a vágólapra teszi);
- hogy hányszor töltöttek le valamit, a címsorban és a cím mellett.

Az oldal felsorolja, mi van megosztva: minden fájlt letöltésre, minden könyvtárat a tartalmát tartalmazó zipként, és
ha több van, mindent egyetlen zipben. A megosztás befejezéséhez zárja be az ablakot, vagy nyomja meg a *Leállítás*
gombot; akkor is véget ér, amikor a Navigator kilép. Megosztás közben tovább dolgozhat a Navigatorban.

## Amit a biztonságról érdemes tudni

- A cím egy véletlen kódot tartalmaz. Az az eszköz, amelyiknek nincs meg (vagy rossz kódot használ), *not found*
  választ kap, és soha semmi más nem kerül felkínálásra: csak az, amit kijelölt, soha a számítógép más fájljai. Egy
  megosztott könyvtáron belüli hivatkozás, amely azon kívülre mutat, kimarad a könyvtár zipjéből.
- A megosztás csak a helyi hálózaton érhető el, és csak addig tart, amíg az ablaka nyitva van.
- Az oldal egyszerű HTTP, nem HTTPS: bárki ugyanazon a hálózaton, aki látja a címet, letöltheti a fájlokat.
  Megbízható hálózaton használja (otthon, ne egy kávézó Wi-Fi-jén).
- A számítógép tűzfala kizárhatja a többi eszközt: engedélyezze a címben látható portot, vagy állítson be egy rögzített
  portot (lásd lent), és azt engedélyezze.

## Fájlok fogadása

Ha az `allow_upload` be van kapcsolva, az oldalon a *Send files here* (fájlok küldése ide) is megjelenik: a telefonról
küldött fájlok a panel könyvtárába kerülnek, a saját nevükön (számozva, ha a név foglalt), mindegyik legfeljebb a
korlát méretével. Kezdetben ki.

## Beállítások

A `navigator.ini` fájlban, a `[plugin_share]` alatt:

| Beállítás | Mit csinál |
|---|---|
| `allow_upload` | Az oldal fogadja a neki küldött fájlokat (kezdetben ki) |
| `max_upload_mib` | A legnagyobb küldhető fájl, MiB-ban (2048) |
| `address` | A cím, amelyen a megosztás történik; üresen a számítógép címe a helyi hálózaton |
| `port` | A port; 0 (kezdetben): bármely szabad port |

A QR-kódhoz a `segno` Python-csomag szükséges; nélküle az ablak csak a címet mutatja.
