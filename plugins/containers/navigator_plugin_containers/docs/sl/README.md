# Vsebniki in Android

Vtičnik Containers and Android odpre na plošči datoteke v delujočem vsebniku Docker ali Podman ali na telefonu ali
tablici Android: po njih lahko brskate, jih prikažete in urejate ter z `F5` kopirate datoteke noter in ven. Tam odpre
tudi lupino. Vsak korak zažene ukaz: `docker exec`, `podman exec` ali `adb shell`, zato mora biti ukaz nameščen.
Ukaz v meniju, ki mu manjka ukaz, je siv, njegov opis orodja pa pove, kaj namestiti.

## Odpiranje vsebnika ali naprave

`Orodja > Povezava > Vsebnik Docker...`, *Vsebnik Podman...* ali *Naprava Android (adb)...* (tudi pod *Povezava* v
seznamu `Alt+F1`/`Alt+F2`) odpre upravitelja povezav, kot ga imajo drugi protokoli. Pod vašimi shranjenimi povezavami
izpiše, kaj je tam zdaj: delujoče vsebnike z njihovimi slikami ali priključene naprave z njihovimi modeli. Izberite
enega in pritisnite *Poveži*. `Ctrl+R` znova prebere seznam, *Novo* pa izbranega obdrži kot shranjeno povezavo.

| Vrstica | Kaj je |
|---|---|
| *Container* | Ime ali ID vsebnika |
| *Uporabnik* | Kot kdo naj teče v vsebniku (`exec -u`). Prazno pomeni lastnega uporabnika vsebnika |
| *Serijska št.* | Serijska številka naprave, kot jo izpiše `adb devices`. Naprava v omrežju ima zraven tudi vrata |
| *Mapa* | Kje se plošča začne. Prazno pomeni delovno mapo vsebnika ali `/sdcard` na napravi |

Iz ukazne vrstice: `nav docker://web/srv`, `nav podman://box/` ali `nav adb://R58M123ABC/sdcard/DCIM`.

Naprava mora imeti vklopljeno razhroščevanje USB in ga dovoliti za ta računalnik. Naprava, ki tega še ni dovolila, je
navedena kot *unauthorized*; dovolite ga na napravi in poskusite znova.

## Kaj deluje

Prikaz, urejanje, kopiranje noter in ven, ustvarjanje map, preimenovanje, brisanje, atributi in povezave delujejo
kot na strežniku. Vsebnik potrebuje lupino (`sh`) in običajna orodja (`ls`, `stat`, `cat`), da se njegove datoteke
lahko preberejo; vsebnika, zgrajenega brez njih, ni mogoče odpreti, kar Navigator pove. Vsebnik, ki se ustavi, medtem
ko je prikazan, zapre povezavo, plošča pa se vrne na disk.

## Lupina tam

`Orodja > Oddaljena lupina > Vsebnik Docker...`, *Vsebnik Podman...* ali *Naprava Android (adb)...* izbere mesto v
istem upravitelju povezav in tam odpre lupino v oknu: `docker exec -it` s prijavno lupino uporabnika ali `adb shell`,
v izbrani mapi. Okno se zapre, ko se lupina konča, in ostane odprto, ko ni uspel že sam ukaz, da lahko preberete
zakaj.
