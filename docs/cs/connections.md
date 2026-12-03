# Spojení

Jak se panel umístí na server a jak se uchovávají spojení, která používáte. Co je který druh místa a jaké jsou
další cesty, jak se na něj dostat, popisuje stránka [Místa jiná než disk](drives.md).

## Správce spojení

Každá položka nabídky *Nástroje > Spojení*, například *SSH (SFTP)* (`Alt+F11`), otevře vlevo uchovaná spojení
daného protokolu a vpravo řádky jednoho spojení.

![Dialogové okno Spojení SSH: vlevo tři uložená spojení, vpravo název, hostitel, uživatel, port a adresář prvního z nich](shots/link-manager.svg)

- Dialogové okno se otevře s prázdnými řádky. Vyplňte je a stiskněte *Připojit* pro spojení, které se neuchovává.
- Zvolte spojení v seznamu *Uložená*, aby se přeneslo do řádků. Dvojklik se k němu připojí.
- *Vytvořit* vytvoří uchovávané spojení pod názvem, který můžete přepsat. *Uložit* uchová, co jste změnili; změněné
  spojení je označeno `*` a při jeho opuštění se Navigator zeptá, zda uložit. *Odstranit* spojení odstraní.
- *Připojit* pošle aktivní panel tam. Z nabídky *Nástroje > Vzdálený shell* místo toho otevře shell v okně.

Řádky jsou řádky [spojení](#spojení-1). Každý si pamatuje, co obsahoval dříve; `Down` na řádku otevře jeho
historii.

Správce SSH má ještě tři:

- *Volby ssh* se předají programu `ssh`, když se otevírá vzdálený shell.
- *Tunely* nastaví [přesměrování portů](#přesměrování-portů) spojení.
- *Klíč na server* umístí jeden z vašich veřejných klíčů na server, aby další připojení nepotřebovala heslo.

Tlačítko *Konfigurovat* správce rclone spustí `rclone config`, kterým se nastavují vzdálená úložiště.

## Spojení

![Vyplněné dialogové okno Spojení SSH: hostitel, uživatel, port, adresář a název a volba Zachovat v seznamu spojení](shots/connect.svg)

| Řádek | Co to je |
|---|---|
| *Hostitel* | Název nebo adresa serveru. Pro SSH funguje i název `Host` z `~/.ssh/config` a to, co soubor uvádí, doplní prázdného uživatele a port |
| *Uživatel* | Uživatel, jako který se připojuje |
| *Port* | Port, když to není obvyklý port protokolu |
| *Adresář* | Kde panel na serveru začíná |
| *Název* | Název, pod kterým se spojení uchovává |

Řádky se mezi protokoly trochu liší: spojení FTP má volbu *Šifrovat TLS*, která z něj udělá FTPS, a místo GVfs/KIO
má jen *Název* a *URI*.

*Zachovat v seznamu spojení* uloží spojení pod jeho názvem, aby se dalo znovu připojit jedním krokem.

## Hesla a fráze

Na heslo serveru nebo na heslovou frázi soukromého klíče se Navigator zeptá, když je spojení potřebuje. *Uložit do
klíčenky* si je zapamatuje v klíčence pracovní plochy, takže se už znovu neptá. Zobrazuje se jen tam, kde je
klíčenka, do které je lze uložit.

## Neznámý klíč hostitele

Když se k serveru SSH připojujete poprvé, jeho klíč hostitele není v `~/.ssh/known_hosts` a budete dotázáni, zda
pokračovat, stejně jako se ptá `ssh`.

![Otázka Neznámý hostitel SSH: hostitel, typ a otisk jeho klíče a tlačítka Přijmout, Uložit a Storno](shots/host-key.svg)

- *Přijmout* klíči důvěřuje jen pro toto spojení.
- *Uložit* jej navíc zapíše do `~/.ssh/known_hosts`, takže už nebudete dotázáni.
- *Storno* se nepřipojí.

Před přijetím porovnejte zobrazený otisk s otiskem, který jste dostali od správce serveru.

## Přesměrování portů

*Tunely* ve správci SSH vypisují přesměrování portů spojení. *Přidat*, *Upravit* a *Odstranit* mění seznam, který
se uchová se spojením, když jej uložíte.

![Dialogové okno Přesměrování portů: dvě lokální přesměrování, jedno vzdálené a jedno dynamické SOCKS, s tlačítky Přidat, Upravit a Odstranit](shots/port-forwards.svg)

| Druh | Co dělá |
|---|---|
| *Lokální (-L)* | Port na tomto počítači vede k cíli, dosaženému ze serveru |
| *Vzdálené (-R)* | Port na serveru vede k cíli, dosaženému z tohoto počítače |
| *Dynamické, SOCKS (-D)* | Port na tomto počítači je proxy SOCKS přes server |

*Adresa naslouchání* a *Port naslouchání* jsou konec, který čeká na spojení, a *Cílový hostitel* a *Cílový port*
místo, kam jsou posílána. Dynamické přesměrování cíl nemá.

## Uložená spojení

*Nástroje > Uložená spojení* vypisuje uchovaná spojení všech protokolů v jednom dialogovém okně. *Připojit* otevře
spojení pod kurzorem, *Upravit* je změní, *Přidat* vytvoří nové a *Odstranit* je odstraní. Změny se uchovají, když
okno opustíte tlačítkem *OK*.

![Dialogové okno Uložená spojení: pět spojení přes SFTP, FTP, SMB a S3, každé se svým názvem, protokolem a serverem](shots/saved-links.svg)

*Nástroje > Odpojit*, `Alt+H`, zavře spojení; panel, který je zobrazoval, se vrátí na disk.
