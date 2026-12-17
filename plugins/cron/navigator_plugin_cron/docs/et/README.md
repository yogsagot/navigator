# Cron

Plugin cron näitab ühes aknas kõike, mis selles arvutis ajakava järgi töötab: teie enda crontabi, süsteemi crontabe
(`/etc/crontab` ja `/etc/cron.d`) ning systemd taimereid, nii süsteemi omi kui ka teie omi.

## Aken

`Tööriistad > Pluginad > Cron-tööd ja taimerid...` avab selle. Iga rida on töö või taimer, esimesena see, mis käivitub
järgmisena:

| Veerg | Mida see näitab |
|---|---|
| *Järgmine* | Millal see järgmisena käivitub, arvutatuna ajakavast (taimeri puhul nii, nagu systemd ütleb); `@reboot` töö puhul, mis käivitub algkäivitusel |
| *Ajakava* | Croni ajakava (`*/15 * * * *`, `@daily`) või *taimer* |
| *Kasutaja* | Kelle nimel see töötab |
| *Allikas* | `crontab` teie omade puhul, süsteemifaili nimi või taimeri üksus (*(teie)* teie enda omade puhul) |
| *Käsk* | Mis käivitatakse, või teenus, mille taimer käivitab |

Rea kohtspikker ütleb, millal taimer viimati käivitus ja millise faili millisel real töö asub. Töö, mis oma ajakava
järgi enam ei käivitu, on tuhm. `Ctrl+R` loeb kõik uuesti.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| `F4`, `Enter` | *Muuda*: teie crontab või süsteemifail, milles töö on, Navigatori redaktoris |
| `Ins` | *Uus*: teie crontab redaktoris koos reaga, mis selgitab, kuidas tööd kirja panna |
| `F3` | *Logi*: taimeri teenuse logi, mida vaaturis jälgitakse (cron kirjutab oma tööde väljundi süsteemilogisse või saadab selle e-postiga) |
| `F5` | *Käivita kohe*: taimeri teenus käivitatakse kohe; cron-töö käsk pannakse käsureale, et saaksite selle läbi lugeda ja käivitada |

## Oma crontabi muutmine

`F4` ühel teie töödest (või `Ins`) avab teie crontabi redaktoris. Kui selle salvestate (`F2`), paigaldatakse see
käsuga `crontab` ja aken loeb selle uuesti. Kui cron selle tagasi lükkab -- viga ajakavas --, näidatakse, mida cron
ütles, ja midagi ei muutu: parandage rida ja salvestage uuesti.

Süsteemi crontabid avanevad sellisena, nagu need on; nende salvestamiseks on vaja rooti õigusi, mida redaktor pakub
(*Rootina*). Taimer on systemd üksus: muutke seda menüüs `Tööriistad > Pluginad > Teenused` (`F4`).
