# Zálohy

Zásuvný modul backups otevírá repozitáře [restic](https://restic.net) a [BorgBackup](https://www.borgbackup.org)
v panelu. Snímky repozitáře se zobrazují jako adresáře a v každém z nich je to, co uložil. `F3` zobrazí soubor tak,
jak tehdy vypadal, a `F5` zkopíruje soubory a adresáře ven do druhého panelu: můžete obnovit jen to, co potřebujete,
aniž byste obnovovali celý snímek. Odsud nelze v repozitáři nic změnit.

Zásuvný modul spouští `restic` nebo `borg` sám, takže ten, který používáte, musí být nainstalovaný. Chybí-li příkaz,
jeho položka nabídky zešedne a řekne, co nainstalovat.

## Otevření repozitáře

- `Nástroje > Spojení > Repozitář restic...` nebo `Repozitář borg...`, nebo tytéž položky pod *Spojení* v seznamu
  `Alt+F1`/`Alt+F2`. Zadejte repozitář tak, jak byste ho předali nástroji: adresář jako `/srv/backup`, nebo vzdálený
  jako `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` či `ssh://ann@nas/./borg`.
- Na adresáři repozitáře v panelu položka *Zásuvné moduly > Otevřít jako repozitář záloh* z místní nabídky.

`Alt+H` (Odpojit) ho zavře, stejně jako každé spojení.

## Co se zobrazuje

| Kde | Co |
|---|---|
| Kořen | restic: každý snímek, pojmenovaný podle doby pořízení a svého krátkého id (`2026-12-08_101500_ab12cd34`). borg: každý archiv pod vlastním názvem |
| Uvnitř snímku | Soubory a adresáře, které uložil, s jejich velikostmi, časy a oprávněními; odkazy ukazují, kam směřovaly |

restic vypisuje po jednom adresáři, takže i obrovský snímek se otevře rychle. borg umí vypsat archiv jen celý, proto
první krok do archivu borg načte všechny jeho názvy souborů (jednou: seznam se uchová). Velký archiv může chvíli
trvat.

`F3` nejprve stáhne celý soubor, protože žádný z obou nástrojů neumí přečíst jen část souboru.

## Hesla

Je-li repozitář šifrovaný, Navigator se zeptá na jeho heslo (borg mu říká heslová fráze) a *Uložit do klíčenky* ho
uchová v klíčence pracovního prostředí. K nástroji se dostane přes jeho prostředí (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), nikdy přes příkazový řádek, který by mohly vidět jiné programy.

Pokud už vaše prostředí dává nástroji heslo (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND`
a podobně), na nic se neptá.

Zásuvný modul čte repozitáře restic bez zamykání (`--no-lock`), takže je může procházet, i když právě běží záloha. Pro
borg se používá příkazový řádek verze 1.x.
