# Kontejnery a Android

Zásuvný modul Kontejnery a Android otevírá v panelu soubory uvnitř běžícího kontejneru Docker nebo Podman nebo na
telefonu či tabletu s Androidem: můžete je procházet, zobrazovat a upravovat a pomocí `F5` kopírovat soubory dovnitř
i ven. Otevírá tam také shell. Každý krok spouští příkaz: `docker exec`, `podman exec` nebo `adb shell`, takže příkaz
musí být nainstalovaný. Položka, jejíž příkaz chybí, je zašedlá a její bublinová nápověda říká, co nainstalovat.

## Otevření kontejneru nebo zařízení

`Nástroje > Spojení > Docker kontejner...`, *Podman kontejner...* nebo *Zařízení Android (adb)...* (také pod
*Spojení* v seznamu `Alt+F1`/`Alt+F2`) otevře správce spojení jako u ostatních protokolů. Pod vašimi uloženými
spojeními vypíše, co tam právě je: běžící kontejnery s jejich obrazy, nebo připojená zařízení s jejich modely. Jedno
zvolte a stiskněte *Připojit*. `Ctrl+R` načte seznam znovu a *Vytvořit* uchová zvolené jako uložené spojení.

| Řádek | Co to je |
|---|---|
| *Kontejner* | Název nebo ID kontejneru |
| *Uživatel* | Pod kým se uvnitř kontejneru spouští (`exec -u`). Prázdný znamená vlastního uživatele kontejneru |
| *Sériové číslo* | Sériové číslo zařízení, jak ho vypisuje `adb devices`. Zařízení v síti má i svůj port |
| *Adresář* | Kde panel začíná. Prázdný znamená pracovní adresář kontejneru, nebo `/sdcard` na zařízení |

Z příkazového řádku: `nav docker://web/srv`, `nav podman://box/` nebo `nav adb://R58M123ABC/sdcard/DCIM`.

Zařízení musí mít zapnuté ladění přes USB a povolené pro tento počítač. Zařízení, které to ještě nepovolilo, se
vypisuje jako *unauthorized*; povolte to na zařízení a zkuste to znovu.

## Co funguje

Zobrazování, úpravy, kopírování dovnitř i ven, vytváření adresářů, přejmenování, mazání, atributy i odkazy fungují
všechny jako na serveru. Kontejner potřebuje shell (`sh`) a obvyklé nástroje (`ls`, `stat`, `cat`), aby se daly číst
jeho soubory; kontejner sestavený bez nich nelze otevřít, což Navigator oznámí. Kontejner, který se zastaví, zatímco je
zobrazen, uzavře spojení a panel se vrátí na disk.

## Shell tamtéž

`Nástroje > Vzdálený shell > Docker kontejner...`, *Podman kontejner...* nebo *Zařízení Android (adb)...* vybere místo
ve stejném správci spojení a otevře tam shell v okně: `docker exec -it` s přihlašovacím shellem uživatele, nebo
`adb shell`, ve zvoleném adresáři. Okno se zavře, když shell skončí, a zůstane otevřené, když selhal samotný příkaz,
abyste si mohli přečíst proč.
