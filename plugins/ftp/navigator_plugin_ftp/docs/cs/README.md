# FTP

Zásuvný modul FTP otevírá v panelu soubory serveru FTP nebo FTPS: můžete je procházet, zobrazovat a upravovat
a pomocí `F5` je kopírovat dovnitř i ven. Nepotřebuje nic instalovat: FTP je součástí Pythonu.

## Otevření serveru

`Nástroje > Spojení > FTP...` (nebo *FTP* pod *Spojení* v seznamu `Alt+F1`/`Alt+F2`) otevře správce spojení jako
u ostatních protokolů (stránka *Spojení* v Nápovědě), s jedním řádkem navíc:

- *Šifrovat TLS (FTPS)*: zaškrtnuto, relace i data jdou přes TLS (`ftps://`); nezaškrtnuto, prosté FTP (`ftp://`).
  Nové spojení začíná nezaškrtnuté.

Prázdný *Uživatel* se přihlásí jako anonymous (anonymně). Heslo se vyžádá, když ho server chce, a lze ho uchovat
v klíčence pracovní plochy.

Z příkazového řádku: `nav ftp://user@host/dir` nebo `nav ftps://host/`.

## Co funguje

Výpis, zobrazení, úpravy, kopírování dovnitř i ven, vytváření adresářů, přejmenování, mazání a změna oprávnění
fungují jako na disku. Server, který vypisuje soubory pomocí `MLSD`, dává jejich přesné časy; `LIST` staršího serveru
se přečte, jak nejlépe to jde. Spojení, které server přeruší, se naváže znovu.
