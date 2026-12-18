# Trezory

Zásuvný modul trezorov otvára šifrované trezory v paneli: zadáte heslo a panel zobrazí súbory v trezore, dešifrované,
aby ste s nimi mohli pracovať ako s akýmkoľvek adresárom. Zamknutím trezora sa trezor znova zatvorí.

| Druh | Čo je trezor | Potrebuje |
|---|---|---|
| gocryptfs | Adresár, ktorý obsahuje `gocryptfs.conf` | `gocryptfs` a FUSE |
| CryFS | Adresár, ktorý obsahuje `cryfs.config` | `cryfs` a FUSE |
| VeraCrypt | Súbor zväzku, `.hc` (alebo `.tc` TrueCryptu) | `veracrypt` a oprávnenie pripájať (žiada oň cez sudo) |

Pri druhu, ktorého program nie je nainštalovaný, sa uvedie, čo treba nainštalovať.

## Otvorenie

- `Enter` na súbore `gocryptfs.conf` alebo `cryfs.config` trezora, alebo na zväzku VeraCryptu.
- `Disk > Zásuvné moduly > Šifrované trezory > Otvoriť trezor...`: trezor pod kurzorom alebo adresár trezora, v ktorom je panel.
- *Otvoriť trezor...* v kontextovej ponuke trezora (pod *Zásuvné moduly*).

Heslo sa vypýta v okne (znova, ak bolo nesprávne) a nástroju sa odovzdá súkromne: nikdy sa neobjaví na príkazovom
riadku, ktorý by mohli vidieť iní používatelia. Trezor sa otvorí v súkromnom adresári Navigatora a panel prejde
tam. Otvorené trezory sú uvedené v zozname `Alt+F1`/`Alt+F2`.

## Zamknutie

`Disk > Zásuvné moduly > Šifrované trezory > Zamknúť trezor` zamkne trezor, v ktorom je panel (alebo sa opýta ktorý, ak je ich otvorených viac), a
*Zamknúť všetky* zamkne všetky. Každý panel v ňom sa najprv vráti do adresára, v ktorom trezor leží, aby ho nič
nedržalo otvorený; trezor, ktorý je ešte chvíľu zaneprázdnený, sa skúsi zamknúť znova.

Keď sa Navigator ukončí, trezory, ktoré otvoril, sa zamknú. Trezor, ktorý zostal otvorený po relácii, ktorá sa
neskončila normálne, sa upratá pri ďalšom spustení.

## Nastavenia

V `navigator.ini` pod `[plugin_vaults]`:

| Nastavenie | Čo robí |
|---|---|
| `enter_opens_vault` | `Enter` na konfiguračnom súbore alebo zväzku trezora otvorí trezor (na začiatku zapnuté); keď je vypnuté, `Enter` ho otvorí ako akýkoľvek súbor |
| `lock_on_exit` | Zamknúť otvorené trezory, keď sa Navigator ukončí (na začiatku zapnuté) |
