# FTP

Zásuvný modul FTP otvorí v paneli súbory servera FTP alebo FTPS: môžete ich prechádzať, zobrazovať a upravovať a
pomocou `F5` ich kopírovať dnu aj von. Nič netreba inštalovať: FTP je súčasťou Pythonu.

## Otvorenie servera

`Nástroje > Pripojenie > FTP...` (alebo *FTP* v časti *Pripojenie* zoznamu `Alt+F1`/`Alt+F2`) otvorí správcu
pripojení ako pri ostatných protokoloch (stránka *Pripojenia* v Pomocníkovi) s jedným riadkom navyše:

- *Šifrovať cez TLS (FTPS)*: ak je zaškrtnuté, relácia aj dáta idú cez TLS (`ftps://`); ak nie, obyčajné FTP
  (`ftp://`). Nové pripojenie začína nezaškrtnuté.

Ak *Používateľ* zostane prázdny, prihlási sa ako anonymný. Heslo sa pýta, keď ho server chce, a dá sa uchovať v
kľúčenke pracovného prostredia.

Z príkazového riadka: `nav ftp://user@host/dir` alebo `nav ftps://host/`.

## Čo funguje

Výpis, zobrazovanie, úpravy, kopírovanie dnu a von, vytváranie adresárov, premenovanie, mazanie a zmena oprávnení
fungujú ako na disku. Server, ktorý vypisuje svoje súbory pomocou `MLSD`, dáva ich presné časy; `LIST` staršieho
servera sa prečíta, ako najlepšie sa dá. Pripojenie, ktoré server preruší, sa nadviaže znova.
