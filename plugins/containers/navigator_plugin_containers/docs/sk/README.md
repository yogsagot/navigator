# Kontajnery a Android

Zásuvný modul Containers and Android otvorí v paneli súbory vnútri bežiaceho kontajnera Docker alebo Podman alebo v
telefóne či tablete s Androidom: môžete ich prechádzať, zobrazovať a upravovať a pomocou `F5` kopírovať súbory dnu aj
von. Otvorí tam aj shell. Každý krok spúšťa príkaz: `docker exec`, `podman exec` alebo `adb shell`, takže príkaz musí
byť nainštalovaný. Položka, ktorej príkaz chýba, je sivá a jej bublinová nápoveda povie, čo nainštalovať.

## Otvorenie kontajnera alebo zariadenia

`Nástroje > Pripojenie > Kontajner Docker...`, *Kontajner Podman...* alebo *Zariadenie Android (adb)...* (aj v časti
*Pripojenie* zoznamu `Alt+F1`/`Alt+F2`) otvorí správcu pripojení ako pri ostatných protokoloch. Pod vašimi uloženými
pripojeniami vypíše, čo je k dispozícii teraz: bežiace kontajnery s ich obrazmi alebo pripojené zariadenia s ich
modelmi. Jedno vyberte a stlačte *Pripojiť*. `Ctrl+R` načíta zoznam znova a *Nové* uchová vybrané ako uložené
pripojenie.

| Riadok | Čo to je |
|---|---|
| *Container* | Názov alebo ID kontajnera |
| *Používateľ* | Pod kým sa má vnútri kontajnera spúšťať (`exec -u`). Prázdny znamená vlastného používateľa kontajnera |
| *Sériové číslo* | Sériové číslo zariadenia, ako ho vypíše `adb devices`. Zariadenie v sieti má aj svoj port |
| *Adresár* | Kde panel začne. Prázdny znamená pracovný adresár kontajnera, alebo `/sdcard` v zariadení |

Z príkazového riadka: `nav docker://web/srv`, `nav podman://box/` alebo `nav adb://R58M123ABC/sdcard/DCIM`.

Zariadenie musí mať zapnuté ladenie cez USB a povolené pre tento počítač. Zariadenie, ktoré ho ešte nepovolilo, je
uvedené ako *unauthorized*; povoľte ho v zariadení a skúste to znova.

## Čo funguje

Zobrazovanie, úpravy, kopírovanie dnu a von, vytváranie adresárov, premenovanie, mazanie, atribúty a odkazy fungujú
ako na serveri. Kontajner potrebuje shell (`sh`) a bežné nástroje (`ls`, `stat`, `cat`), aby sa jeho súbory dali
čítať; kontajner zostavený bez nich sa otvoriť nedá, čo Navigator oznámi. Kontajner, ktorý sa zastaví, kým je
zobrazený, zatvorí pripojenie a panel sa vráti na disk.

## Shell v ňom

`Nástroje > Vzdialený shell > Kontajner Docker...`, *Kontajner Podman...* alebo *Zariadenie Android (adb)...* vyberie
miesto v tom istom správcovi pripojení a otvorí tam shell v okne: `docker exec -it` s prihlasovacím shellom
používateľa alebo `adb shell`, vo vybranom adresári. Okno sa zatvorí, keď shell skončí, a zostane otvorené, keď zlyhal
samotný príkaz, aby ste si mohli prečítať prečo.
