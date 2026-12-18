# Adresáre HTTP

Zásuvný modul Adresáre HTTP otvorí v paneli výpis adresára z webového servera: stránky, ktoré Apache, nginx,
lighttpd, Caddy alebo `python -m http.server` vytvárajú z adresára, napríklad zrkadlo distribúcie, súbory na
stiahnutie zo zostavovacieho servera alebo zdieľaný priečinok kolegu. Ich súbory sa vypíšu ako súbory adresára. `F3`
jeden zobrazí, `F5` skopíruje súbory do druhého panela a `Enter` vojde do adresára.

## Otvorenie

- `Nástroje > Pripojenie > Adresár HTTP...` alebo *Adresár HTTP...* v časti *Pripojenie* zoznamu `Alt+F1`/`Alt+F2`:
  napíšte adresu, napríklad `https://mirror.example.org/pub/`.
- Z príkazového riadka pri spustení: `nav https://mirror.example.org/pub/`.

`Alt+H` (Odpojiť) ho zatvorí, ako každé pripojenie.

## Čo sa zobrazí

Názvy pochádzajú z odkazov stránky: každý odkaz na niečo v tom adresári je položka a odkaz končiaci na `/` je
adresár. Odkazy inam, odkazy stránky na triedenie a jej nadradený adresár sa vynechajú. Čas a veľkosť sú tie, ktoré
ukazuje stránka. Mnohé servery veľkosť zaokrúhľujú (`12K`), takže veľkosti v paneli môžu byť približné; pri
zobrazovaní alebo kopírovaní sa použije presná veľkosť zo servera.

`F3` číta veľký súbor po častiach, keď to server dovolí, takže veľký súbor sa otvorí hneď. Inak sa súbor najprv
stiahne celý. Nič sa nedá zapisovať: kopírovanie do panela, mazanie, premenovanie a vytváranie adresárov sú
nedostupné (sivé).

## Heslá

Server, ktorý žiada heslo, potrebuje v adrese prihlasovacie meno: `https://ann@files.example.org/private/`.
Navigator sa potom spýta na heslo a *Uložiť do kľúčenky* ho uchová v kľúčenke pracovného prostredia. Posiela sa iba
tomuto serveru a neodovzdáva sa tam, kam server presmeruje.

Pre všetko, čo potrebuje heslo, uprednostnite adresy `https://`: cez `http://` ide heslo nešifrované.
