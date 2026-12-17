# Cron

Vtičnik cron v enem oknu prikaže vse, kar se na tem računalniku izvaja po urniku: vaš lastni crontab, sistemske
crontabe (`/etc/crontab` in `/etc/cron.d`) ter časovnike systemd, sistemske in vaše lastne.

## Okno

Odpre ga `Orodja > Vtičniki > Opravila cron in časovniki...`. Vsaka vrstica je opravilo ali časovnik, prvo tisto, ki
se bo zagnalo najprej:

| Stolpec | Kaj prikaže |
|---|---|
| *Naslednji* | Kdaj se bo naslednjič zagnalo, izračunano iz urnika (za časovnik, kot pravi systemd); `@reboot` za opravilo, ki se zažene ob zagonu sistema |
| *Urnik* | Urnik cron (`*/15 * * * *`, `@daily`) ali *časovnik* |
| *Uporabnik* | Kot kdo se izvaja |
| *Vir* | `crontab` za vaša, ime sistemske datoteke ali enota časovnika (*(vaš)* za vaše lastne) |
| *Ukaz* | Kaj se izvede, ali storitev, ki jo zažene časovnik |

Namig vrstice pove, kdaj se je časovnik nazadnje zagnal ter v kateri vrstici katere datoteke je opravilo. Opravilo, ki
se po svojem urniku ne bo več zagnalo, je zatemnjeno. `Ctrl+R` znova prebere vse.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| `F4`, `Enter` | *Uredi*: vaš crontab ali sistemsko datoteko, v kateri je opravilo, v urejevalniku Navigatorja |
| `Ins` | *Nova*: vaš crontab v urejevalniku, z vrstico, ki pove, kako se opravilo zapiše |
| `F3` | *Dnevnik*: dnevnik storitve časovnika, ki mu sledi pregledovalnik (cron izhod svojih opravil piše v sistemski dnevnik ali ga pošlje po pošti) |
| `F5` | *Zaženi zdaj*: storitev časovnika se zažene takoj; ukaz opravila cron se postavi v ukazno vrstico, da ga preberete in zaženete |

## Urejanje vašega crontaba

`F4` na enem od vaših opravil (ali `Ins`) odpre vaš crontab v urejevalniku. Ko ga shranite (`F2`), se namesti z
ukazom `crontab` in okno ga znova prebere. Če ga cron zavrne -- napaka v urniku --, se prikaže, kar je cron rekel, in
nič se ne spremeni: popravite vrstico in znova shranite.

Sistemski crontabi se odprejo takšni, kot so; za njihovo shranjevanje je potreben root, ki ga ponudi urejevalnik (*Kot
root*). Časovnik je enota systemd: uredite ga v `Orodja > Vtičniki > Storitve` (`F4`).
