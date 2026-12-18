# SMB (sdílení Windows)

Zásuvný modul SMB otevírá v panelu soubory sdílené složky Windows nebo Samba: můžete je procházet, zobrazovat
a upravovat a pomocí `F5` je kopírovat dovnitř i ven. Potřebuje balíček Pythonu `smbprotocol`, který se nainstaluje
spolu se zásuvným modulem.

## Otevření sdílení

`Nástroje > Spojení > SMB (sdílení Windows)...` (nebo *SMB* pod *Spojení* v seznamu `Alt+F1`/`Alt+F2`) otevře správce
spojení jako u ostatních protokolů (stránka *Spojení* v Nápovědě). První jméno na řádku *Sdílení/adresář* je sdílení
a to, co za ním následuje, adresář uvnitř: `public/docs`. Je-li prázdný, panel vypíše sdílení serveru.

Heslo se vyžádá, když ho server chce, a lze ho uchovat v klíčence pracovní plochy. Bez *Uživatel* se Navigator připojí
jako host, nebo s lístkem Kerberos, který už máte.

Z příkazového řádku: `nav smb://user@server/share/dir`.

## Co funguje

Výpis, zobrazení, úpravy, kopírování dovnitř i ven, vytváření adresářů, přejmenování a mazání fungují jako na disku.
Oprávnění Windows se nezobrazují ani nemění.
