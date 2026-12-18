# Levelek

A mail bővítmény úgy nyitja meg a levélfájlokat, ahogy a Navigator egy zipet: az `Enter` egy `.eml` (egyetlen üzenet)
vagy egy `.mbox` (sok üzenetet tartalmazó postafiók) fájlon belép abba. A tartalmát az `F3` mutatja meg, a
mellékleteket pedig az `F5` másolja át a másik panelre. Belül semmi sem módosítható.

## Mi van benne

Egy `.mbox` minden üzenethez egy könyvtárat tartalmaz, a fájlbeli sorrendjük szerint számozva, a dátummal és a
tárggyal: `12 2026-12-01 Novemberi számla`. Egy `.eml` ugyanezeket a fájlokat közvetlenül tartalmazza.

| Fájl | Mi ez |
|---|---|
| `message.txt` | Kitől és kinek szól, a dátum és a tárgy, majd az üzenet szövege |
| `message.html` | Az üzenet HTML-változata, ha van neki (az `F3` elrendezve mutatja) |
| `message.eml` | Az üzenet úgy, ahogy a fájlban van, minden fejlécével együtt |
| Minden melléklet | A saját nevén. Két azonos nevű melléklet számozást kap (`data (2).csv`); a név nélküli neve `attachment-N` |
| Egy továbbított üzenet | `Subject.eml` néven, amelybe az `Enter` szintén belép |

## Egyéb levélfájlok

Az ilyen kiterjesztés nélküli levélfájlt – a Thunderbird `Inbox` fájlját, egy Maildir egyetlen fájlját – a rajta
lenyomott `Ctrl+PgDn` (`Fájl > Archívum > Archívum megnyitása`) nyitja meg.

Egy nagy postafiókot megnyitáskor egyszer olvas be, egy ablak alatt, amelyet az `Esc` leállít.

## Beállítások

`[plugin_mail] enter_opens_mail` a `navigator.ini` fájlban (kezdetben bekapcsolva): kikapcsolva az `Enter` egy `.eml`
vagy `.mbox` fájlon bármely más fájlhoz hasonlóan, a levelezőprogramjában nyitja meg azt; a `Ctrl+PgDn` továbbra is
belép. A következő indításkor lép életbe.
