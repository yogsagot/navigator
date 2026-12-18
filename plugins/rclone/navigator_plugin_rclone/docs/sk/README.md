# rclone

Zásuvný modul rclone otvorí v paneli ľubovoľné vzdialené úložisko, ktoré `rclone` pozná -- Google Drive, OneDrive,
Dropbox, Box, pCloud, Mega, Backblaze B2, server WebDAV a ďalších asi sedemdesiat: môžete ich prechádzať, zobrazovať
a upravovať súbory a pomocou `F5` ich kopírovať dnu aj von. Potrebuje príkaz `rclone`; bez neho je jeho položka sivá.

## Otvorenie vzdialeného úložiska

`Nástroje > Pripojenie > Vzdialené rclone...` (alebo *Vzdialené úložisko rclone* v časti *Pripojenie* zoznamu
`Alt+F1`/`Alt+F2`) otvorí správcu pripojení ako pri ostatných protokoloch (stránka *Pripojenia* v Pomocníkovi). Pod
vašimi uloženými pripojeniami vypíše každé vzdialené úložisko, ktoré nastavil `rclone config`, aj s jeho druhom;
jedno vyberte a stlačte *Pripojiť*. `Ctrl+R` načíta zoznam znova.

- *Vzdialené úložisko* je názov vzdialeného úložiska, presne ako ho pomenoval `rclone config`.
- *Adresár* je miesto, kde panel začne; prázdny znamená koreň úložiska.
- *Konfigurovať...* spustí `rclone config` v okne, aby ste mohli úložiská nastaviť, zmeniť alebo odstrániť.

Konfigurácia rclone uložená šifrovane si raz vypýta svoje heslo a to sa dá uchovať v kľúčenke pracovného prostredia.

Z príkazového riadka: `nav rclone://REMOTE/dir`.

## Čo funguje

Výpis, zobrazovanie, úpravy, kopírovanie dnu a von, vytváranie adresárov, premenovanie a mazanie fungujú ako na
disku, pokiaľ to služba dovolí: úložisko, ktoré nevie premenovať adresár, ho skopíruje a originál vymaže.
