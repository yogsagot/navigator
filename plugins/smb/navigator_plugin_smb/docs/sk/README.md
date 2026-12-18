# SMB (zdieľanie Windows)

Zásuvný modul SMB otvorí v paneli súbory zdieľania Windows alebo Samba: môžete ich prechádzať, zobrazovať a upravovať
a pomocou `F5` ich kopírovať dnu aj von. Potrebuje balík Pythonu `smbprotocol`, ktorý sa nainštaluje spolu so
zásuvným modulom.

## Otvorenie zdieľania

`Nástroje > Pripojenie > SMB (zdieľanie Windows)...` (alebo *SMB* v časti *Pripojenie* zoznamu `Alt+F1`/`Alt+F2`)
otvorí správcu pripojení ako pri ostatných protokoloch (stránka *Pripojenia* v Pomocníkovi). Prvé meno v riadku
*Zdieľanie/adr.* je zdieľanie a to, čo nasleduje, je adresár v ňom: `public/docs`. Ak zostane prázdny, panel vypíše
zdieľania servera.

Heslo sa pýta, keď ho server chce, a dá sa uchovať v kľúčenke pracovného prostredia. Bez *Používateľ* sa Navigator
pripojí ako hosť alebo s lístkom Kerberos, ktorý už máte.

Z príkazového riadka: `nav smb://user@server/share/dir`.

## Čo funguje

Výpis, zobrazovanie, úpravy, kopírovanie dnu a von, vytváranie adresárov, premenovanie a mazanie fungujú ako na disku.
Oprávnenia Windows sa nezobrazujú ani nemenia.
