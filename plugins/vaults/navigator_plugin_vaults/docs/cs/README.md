# Trezory

Zásuvný modul trezorů otevírá šifrované trezory v panelu: zadáte heslo a panel ukáže soubory uvnitř, dešifrované, abyste
s nimi mohli pracovat jako s kterýmkoli adresářem. Zamknutí trezoru jej opět uzavře.

| Druh | Co je trezor | Co potřebuje |
|---|---|---|
| gocryptfs | Adresář obsahující `gocryptfs.conf` | `gocryptfs` a FUSE |
| CryFS | Adresář obsahující `cryfs.config` | `cryfs` a FUSE |
| VeraCrypt | Soubor svazku, `.hc` (nebo `.tc` od TrueCryptu) | `veracrypt` a oprávnění připojovat (žádá o ně přes sudo) |

Druh, jehož program není nainstalován, řekne, co nainstalovat.

## Otevírání

- `Enter` na souboru `gocryptfs.conf` nebo `cryfs.config` trezoru, nebo na svazku VeraCrypt.
- `Disk > Zásuvné moduly > Šifrované trezory > Otevřít trezor...`: trezor pod kurzorem, nebo adresář trezoru, ve kterém
  panel je.
- *Otevřít trezor...* v místní nabídce trezoru (pravé tlačítko myši, pod *Zásuvné moduly*).

Na heslo se ptá dialogové okno (znovu, pokud bylo špatné) a nástroji se předá soukromě: nikdy se neobjeví na příkazovém
řádku, který by mohli vidět jiní uživatelé. Trezor se otevře v soukromém adresáři Navigatoru a panel přejde tam.
Otevřené trezory jsou uvedeny v seznamu `Alt+F1`/`Alt+F2`.

## Zamykání

`Disk > Zásuvné moduly > Šifrované trezory > Zamknout trezor` zamkne trezor, ve kterém panel je (nebo se zeptá který,
když je jich otevřeno několik), a *Zamknout vše* zamkne každý z nich. Každý panel uvnitř se nejprve vrátí do adresáře,
v němž trezor leží, aby jej nic nedrželo otevřený; trezor, který je ještě chvíli zaneprázdněn, se zkusí znovu.

Když se Navigator ukončí, trezory, které otevřel, se zamknou. Trezor, který nechala otevřený relace, jež neskončila
normálně, se uklidí při příštím spuštění.

## Nastavení

V `navigator.ini`, v sekci `[plugin_vaults]`:

| Nastavení | Co dělá |
|---|---|
| `enter_opens_vault` | `Enter` na konfiguračním souboru nebo svazku trezoru otevře trezor (zpočátku zapnuto); vypnuto, `Enter` jej otevře jako kterýkoli soubor |
| `lock_on_exit` | Zamknout otevřené trezory, když se Navigator ukončí (zpočátku zapnuto) |
