# Zálohy

Zásuvný modul backups otvára v paneli repozitáre [restic](https://restic.net) a [BorgBackup](https://www.borgbackup.org).
Snímky repozitára sa zobrazujú ako adresáre a v každom je to, čo uložil. `F3` zobrazí súbor tak, ako vtedy vyzeral, a
`F5` skopíruje súbory a adresáre na druhý panel: obnovíte len to, čo potrebujete, bez obnovy celej snímky. Nič v
repozitári sa odtiaľto nedá zmeniť.

Zásuvný modul sám spúšťa `restic` alebo `borg`, takže ten, ktorý používate, musí byť nainštalovaný. Ak príkaz chýba,
jeho položka ponuky je sivá a povie, čo nainštalovať.

## Otvorenie repozitára

- `Nástroje > Pripojenie > Repozitár restic...` alebo `Repozitár borg...`, prípadne tie isté položky v časti
  *Pripojenie* zoznamu `Alt+F1`/`Alt+F2`. Zadajte repozitár tak, ako by ste ho zadali samotnému nástroju: adresár ako
  `/srv/backup` alebo vzdialený repozitár ako `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` či
  `ssh://ann@nas/./borg`.
- Na adresári repozitára v paneli položka kontextovej ponuky *Zásuvné moduly > Otvoriť ako repozitár záloh*.

`Alt+H` (*Odpojiť*) ho zatvorí, rovnako ako každé pripojenie.

## Čo sa zobrazuje

| Kde | Čo |
|---|---|
| Koreň | restic: každá snímka, pomenovaná podľa času, keď vznikla, a podľa krátkeho identifikátora (`2026-12-08_101500_ab12cd34`). borg: každý archív pod vlastným názvom |
| Vnútri snímky | Súbory a adresáre, ktoré uložila, s veľkosťami, časmi a oprávneniami; odkazy ukazujú, kam smerovali |

restic vypisuje vždy jeden adresár, takže aj obrovská snímka sa otvorí rýchlo. borg vie vypísať archív len celý, preto
prvý vstup do archívu borg načíta všetky názvy jeho súborov (raz: zoznam sa uchová). Veľký archív môže chvíľu trvať.

`F3` najprv stiahne celý súbor, pretože ani jeden nástroj nevie prečítať časť súboru.

## Heslá

Ak je repozitár zašifrovaný, Navigator sa spýta na jeho heslo (borg ho volá prístupová fráza) a *Uložiť do kľúčenky*
ho uchová v kľúčenke pracovnej plochy. Nástroj ho dostane cez svoje prostredie (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`),
nikdy nie na príkazovom riadku, ktorý by videli iné programy.

Ak vaše prostredie už nástroju heslo dáva (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND` a
podobne), na nič sa nepýta.

Zásuvný modul číta repozitáre restic bez ich zamknutia (`--no-lock`), takže ich môže prechádzať aj počas zálohovania.
Pre borg sa používa príkazový riadok verzie 1.x.
