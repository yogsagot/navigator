# Pripojenia

Ako sa panel umiestni na server a ako sa uchovávajú pripojenia, ktoré používate. Čo je každý druh miesta a ďalšie
spôsoby, ako sa k nemu dostať, sú na stránke [Miesta iné ako disk](drives.md).

## Správca pripojení

Každá položka *Nástroje > Pripojenie*, napríklad *SSH (SFTP)* (`Alt+F11`), otvorí vľavo pripojenia uchované pre
daný protokol a vpravo riadky jedného pripojenia.

![Dialógové okno pripojenia SSH: tri uložené pripojenia vľavo, vpravo názov, host, používateľ, port a adresár prvého](shots/link-manager.svg)

- Dialógové okno sa otvorí s prázdnymi riadkami. Vyplňte ich a stlačte *Pripojiť* pre pripojenie, ktoré sa
  neuchováva.
- Vyberte pripojenie v *Uložené*, aby sa vložilo do riadkov. Dvojité kliknutie sa k nemu pripojí.
- *Nové* vytvorí uchované pripojenie pod názvom, ktorý môžete prepísať. *Uložiť* uchová to, čo ste zmenili; zmenené
  pripojenie je označené `*` a pri opustení sa program opýta, či ho uložiť. *Odstrániť* pripojenie odstráni.
- *Pripojiť* pošle aktívny panel tam. Z *Nástroje > Vzdialený shell* namiesto toho otvorí shell v okne.

Riadky sú riadky [pripojenia](#pripojenie). Každý si pamätá, čo obsahoval predtým; `Down` v riadku otvorí jeho
históriu.

Správca SSH má ďalšie tri:

- *Voľby ssh* sa odovzdajú programu `ssh`, keď sa otvorí vzdialený shell.
- *Presmerovania* nastavujú [presmerovania portov](#presmerovania-portov) pripojenia.
- *Kopírovať kľúč* vloží jeden z vašich verejných kľúčov na server, aby ďalšie pripojenia nepotrebovali heslo.

*Konfigurovať* v správcovi rclone spustí `rclone config` na nastavenie vzdialených úložísk.

## Pripojenie

![Dialógové okno pripojenia SSH vyplnené: host, používateľ, port, adresár a názov a Uchovať v zozname pripojení](shots/connect.svg)

| Riadok | Čo to je |
|---|---|
| *Host* | Názov alebo adresa servera. Pre SSH funguje názov `Host` z `~/.ssh/config` a to, čo súbor hovorí, doplní prázdneho používateľa a port |
| *Používateľ* | Používateľ, pod ktorým sa pripojiť |
| *Port* | Port, ak nie je pre protokol obvyklý |
| *Adresár* | Kde panel na serveri začína |
| *Názov* | Názov, pod ktorým sa pripojenie uchováva |

Riadky sa medzi protokolmi trochu líšia: pripojenie FTP má *Šifrovať cez TLS*, čo z neho robí FTPS, a miesto
GVfs/KIO má iba *Názov* a *URI*.

*Uchovať v zozname pripojení* uloží pripojenie pod jeho názvom, aby sa dalo pripojiť znova jedným krokom.

## Heslá a heslové frázy

Heslo servera alebo heslová fráza súkromného kľúča sa pýta, keď ho pripojenie potrebuje. *Uložiť do kľúčenky* si ho
zapamätá v kľúčenke pracovného prostredia, takže sa už nepýta. Zobrazuje sa iba tam, kde je kľúčenka, do ktorej ho
možno uložiť.

## Neznámy kľúč hostiteľa

Pri prvom pripojení k serveru SSH nie je jeho kľúč hostiteľa v `~/.ssh/known_hosts` a program sa opýta, či
pokračovať, rovnako ako `ssh`.

![Otázka Neznámy hostiteľ SSH: hostiteľ, typ jeho kľúča a odtlačok a tlačidlá Prijať, Uložiť a Zrušiť](shots/host-key.svg)

- *Prijať* dôveruje kľúču iba pre toto pripojenie.
- *Uložiť* ho zapíše aj do `~/.ssh/known_hosts`, takže sa už nepýta.
- *Zrušiť* sa nepripojí.

Pred prijatím porovnajte zobrazený odtlačok s tým, ktorý ste dostali od správcu servera.

## Presmerovania portov

*Presmerovania* v správcovi SSH uvádzajú presmerovania portov pripojenia. *Pridať*, *Upraviť* a *Odstrániť* menia
zoznam, ktorý sa uchová s pripojením, keď ho uložíte.

![Dialógové okno Presmerovania portov: dve lokálne presmerovania, jedno vzdialené a jedno dynamické SOCKS, s Pridať, Upraviť a Odstrániť](shots/port-forwards.svg)

| Druh | Čo robí |
|---|---|
| *Lokálne (-L)* | Port na tomto počítači vedie k cieľu, ku ktorému sa dostane server |
| *Vzdialené (-R)* | Port na serveri vedie k cieľu, ku ktorému sa dostane tento počítač |
| *Dynamické, SOCKS (-D)* | Port na tomto počítači je proxy SOCKS cez server |

*Adresa počúvania* a *Port počúvania* sú koniec, ktorý čaká na spojenia, a *Cieľový hostiteľ* a *Cieľový port* sú
miesto, kam sa posielajú. Dynamické presmerovanie nemá cieľ.

## Uložené pripojenia

*Nástroje > Uložené pripojenia* uvádza uchované pripojenia všetkých protokolov v jednom dialógovom okne.
*Pripojiť* otvorí to pod kurzorom, *Upraviť* ho zmení, *Pridať* vytvorí nové a *Odstrániť* ho odstráni. Zmeny sa
uchovajú, keď odídete tlačidlom *OK*.

![Dialógové okno Uložené pripojenia: päť pripojení cez SFTP, FTP, SMB a S3, každé s názvom, protokolom a serverom](shots/saved-links.svg)

*Nástroje > Odpojiť*, `Alt+H`, zatvorí pripojenie; panel, ktorý ho zobrazoval, sa vráti na disk.
