# Ätiýaçlyk nusgalar

backups plagini [restic](https://restic.net) we [BorgBackup](https://www.borgbackup.org) ammarlaryny panelde açýar.
Ammaryň snapşotlary bukjalar hökmünde görkezilýär, olaryň her biriniň içinde bolsa onuň saklan zatlary bar. `F3`
faýly şol wagtky görnüşinde görkezýär, `F5` bolsa faýllary we bukjalary beýleki panele göçürýär: tutuş snapşoty dikeltmän,
diňe size gerek zady dikeldip bilersiňiz. Bu ýerden ammardaky hiç zady üýtgedip bolmaýar.

Plagin `restic` ýa-da `borg` buýrugyny özi işledýär, şonuň üçin siziň ulanýanyňyz gurnalan bolmaly. Ýok buýrugyň menýu
elementi çal reňkde görkezilýär we näme gurnamalydygyny aýdýar.

## Ammary açmak

- `Gurallar > Baglanyşyk > restic ammary...` ýa-da `borg ammary...`, ýa-da `Alt+F1`/`Alt+F2` penjiresinde
  *Baglanyşyk* bölüminiň aşagyndaky şol elementler. Ammary gurala berşiňiz ýaly ýazyň: `/srv/backup` ýaly bukja,
  ýa-da `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` ýa-da `ssh://ann@nas/./borg` ýaly uzakdaky ammar.
- Paneldäki ammaryň bukjasynyň üstünde, sag düwme menýusynyň *Plaginler > Ehtiýat ammary hökmünde açmak* elementi.

`Alt+H` (*Aýyrmak*) ony islendik baglanyşyk ýaly ýapýar.

## Näme görkezilýär

| Nirede | Näme |
|---|---|
| Kök | restic: her snapşot, alnan wagty we gysga kimligi boýunça atlandyrylan (`2026-12-08_101500_ab12cd34`). borg: her arhiw öz ady bilen |
| Snapşotyň içinde | Onuň saklan faýllary we bukjalary, ölçegleri, wagtlary we rugsatlary bilen; baglanyşyklar nirä görkezendiklerini görkezýär |

restic bir gezekde bir bukjany sanawlaýar, şonuň üçin örän uly snapşot hem çalt açylýar. borg arhiwi diňe bütinleýin
sanawlap bilýär, şonuň üçin borg arhiwine ilkinji ädim onuň ähli faýl atlaryny okaýar (bir gezek: sanaw saklanýar).
Uly arhiw birneme wagt alyp biler.

`F3` ilki faýly doly getirýär, sebäbi gurallaryň hiç biri faýlyň bir bölegini okap bilmeýär.

## Parollar

Ammar şifrlenen bolsa, Navigator onuň parolyny soraýar (borg ony passphrase diýip atlandyrýar), *Açarlar toplumyna
ýazmak* bolsa ony iş stolunyň açarlar toplumynda saklaýar. Parol gurala onuň gurşawy arkaly ýetýär (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), hiç haçan beýleki programmalaryň görüp biljek buýruk setirinde däl.

Eger gurşawyňyz gurala parolyny eýýäm berýän bolsa (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` we ş.m.), hiç zat soralmaýar.

Plagin restic ammarlaryny gulplamazdan okaýar (`--no-lock`), şonuň üçin ätiýaçlyk nusga alnyp durka-da gözden geçirip
bilýär. borg üçin 1.x buýruk setiri ulanylýar.
