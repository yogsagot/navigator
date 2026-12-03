# Jiná místa než disk

Panel může zobrazovat víc než adresáře vašeho disku. Ať je kdekoli, soubory se prohlížejí, upravují, kopírují a
mažou stejně.

## Archivy

`Enter` na archivu, například souboru zip nebo tar, do něj vstoupí, jako by to byl adresář. Soubory z něj nebo do
něj kopírujte klávesou `F5`. Vytváření a rozbalování popisuje stránka [Archivy](archives.md).

## Servery, kontejnery a zařízení

*Nástroje > Spojení* otevře panel na jiném počítači nebo službě. Každá položka vede seznam spojení, která jste
navázali, abyste se mohli připojit znovu; jeho dialogové okno popisuje stránka [Spojení](connections.md).

| Položka | Kam se dostane |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Na server přes SSH |
| *FTP* | Na server FTP nebo FTPS |
| *SMB* | Ke sdílené složce Windows |
| *S3* | K bucketu v S3 nebo v kompatibilní službě |
| *Docker kontejner*, *Podman kontejner* | K souborům uvnitř běžícího kontejneru |
| *Android zařízení* | K telefonu nebo tabletu, přes `adb` |
| *rclone úložiště* | K libovolnému úložišti nastavenému v `rclone`, například Google Drive nebo Dropbox |
| *Spojení GVfs/KIO* | Kamkoli, kam dosáhne pracovní plocha, například k telefonu přes MTP nebo k serveru WebDAV |

Položka je zašedlá, když program, který potřebuje, není nainstalován; její popisek tento program uvádí.

Adresu můžete také napsat tam, kde se žádá adresář, například `sftp://user@host/dir` nebo `smb://host/share`.

*Nástroje > Vzdálený shell* otevře shell na serveru, v kontejneru nebo na zařízení. *Nástroje > Odpojit*,
`Alt+H`, ukončí spojení; panel, který jej zobrazoval, se vrátí na disk.

## Svazky

*Disk > Svazky* vypíše disky a výměnná média a připojuje, odpojuje a vysouvá je.

![Okno Svazky: tři svazky s typem, zaplněním, volným místem a velikostí](shots/volumes.svg)

### Obrazy disků

`Enter` na obrazu disku, souboru `.iso` nebo `.img`, nebo *Disk > Připojit obraz* s kurzorem na něm jej připojí
jen pro čtení a otevře v panelu. *Disk > Odpojit obraz*, uvnitř obrazu nebo na něm, jej opět odpojí a panely,
které byly uvnitř, vrátí na soubor obrazu. Vyžaduje to udisks2, které běží na většině pracovních ploch; volba
*ENTER připojí obrazy disků* na stránce [Souborové panely](settings.md#souborové-panely) v nastavení vypne roli klávesy
`Enter`.

## Koš

![Koš v panelu: adresář a čtyři smazané soubory a odkud pochází soubor pod kurzorem a kdy byl smazán](shots/trash.svg)

`F8` přesouvá soubory na disku do Koše místo jejich smazání, když je na stránce
[Souborové panely](settings.md#souborové-panely) v nastavení zaškrtnuta volba *F8 přesouvá do Koše*. Dialogové okno
[Smazat](file-operations.md#mazání) pak má zaškrtnuto *Přesunout do Koše*; zrušte zaškrtnutí, chcete-li soubory
smazat natrvalo. [Zpět](file-operations.md#zpět), `Ctrl+Z`, vrátí poslední přesun do Koše.

*Disk > Koš*, nebo dvojité kliknutí na odpadkový koš, zobrazí soubory v Koši v aktivním panelu. Řádek pod panelem
uvádí, odkud soubor pod kurzorem pochází a kdy byl smazán.

- *Soubor > Obnovit z Koše* vrátí vybrané soubory tam, odkud pocházejí.
- `F8` je tam smaže natrvalo.
- `F5` je zkopíruje ven, jako z kteréhokoli adresáře.

*Disk > Vyprázdnit Koš* po dotazu natrvalo smaže vše, co je v Koši.

## Záložky

`Alt+F1` a `Alt+F2` otevřou seznam adresářů v záložkách pro levý a pravý panel a `Alt+C` pro aktivní.
Klávesy seznamu popisuje stránka [Záložky](bookmarks.md).
