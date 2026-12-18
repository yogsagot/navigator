# rclone

Zásuvný modul rclone otevírá v panelu jakékoli úložiště, které `rclone` zná -- Google Drive, OneDrive, Dropbox, Box,
pCloud, Mega, Backblaze B2, server WebDAV a zhruba sedmdesát dalších: můžete je procházet, zobrazovat a upravovat
soubory a pomocí `F5` je kopírovat dovnitř i ven. Potřebuje příkaz `rclone`; bez něj je jeho položka zašedlá.

## Otevření úložiště

`Nástroje > Spojení > rclone úložiště...` (nebo *Úložiště rclone* pod *Spojení* v seznamu `Alt+F1`/`Alt+F2`) otevře
správce spojení jako u ostatních protokolů (stránka *Spojení* v Nápovědě). Pod vašimi uloženými spojeními vypíše
každé úložiště, které `rclone config` nastavil, s jeho druhem; jedno zvolte a stiskněte *Připojit*. `Ctrl+R` načte
seznam znovu.

- *Úložiště* je název úložiště, přesně tak, jak ho `rclone config` pojmenoval.
- *Adresář* je místo, kde panel začíná; prázdný znamená kořen úložiště.
- *Konfigurovat...* spustí `rclone config` v okně, abyste mohli úložiště nastavit, změnit nebo odstranit.

Konfigurace rclone uložená zašifrovaná se zeptá na své heslo jednou a lze ho uchovat v klíčence pracovní plochy.

Z příkazového řádku: `nav rclone://REMOTE/dir`.

## Co funguje

Výpis, zobrazení, úpravy, kopírování dovnitř i ven, vytváření adresářů, přejmenování a mazání fungují jako na disku,
nakolik to služba dovolí: na úložišti, které neumí přejmenovat adresář, se adresář zkopíruje a originál smaže.
