# Snapşotlar

Snapşotlar plagini bukjanyň ýa-da faýlyň öňki wersiýalaryny faýl ulgamyňyzyň eýýäm saklaýan snapşotlaryndan görkezýär:

| Görnüşi | Nireden gelýär |
|---|---|
| snapper | snapper tarapyndan döredilen Btrfs snapşotlary (openSUSE, Fedora we beýlekiler), seneleri we beýanlary bilen |
| Timeshift | Timeshift-iň snapşotlary, Btrfs režiminde we rsync režiminde (başga diskde hem) |
| ZFS | ZFS dataset-iniň snapşotlary |
| `.snapshot` | NetApp-yň ýa-da başga bir faýl serweriniň NFS ýa-da SMB arkaly hödürleýän snapşotlary |

Hiç zat üýtgedilmeýär: snapşotlar diňe okalýar, bir zady yzyna almak bolsa adaty göçürmedir.

## Öňki wersiýalar

`Disk > Plaginler > Öňki wersiýalar...` işjeň paneliň bukjasyny saklaýan snapşotlary iň täzesinden başlap, senesi, görnüşi, ady we beýany bilen sanawlaýar. Bukja peýda bolmazyndan öň alnan snapşotda *(şonda ýokdy)* ýazylýar. Birini saýlaň: işjeň panel bukjanyň şol snapşotdaky ýagdaýyna, beýleki panel bolsa bukjanyň häzirki ýagdaýyna geçýär. Faýly dikeltmek üçin ony `F5` bilen beýleki tarapa göçüriň.

Panel eýýäm snapşotyň içinde bolanda, sanaw *Häzirki wersiýa* bilen başlanýar; ol paneli bukjanyň häzirki ýagdaýyna gaýtaryp getirýär.

## Snapşot bilen deňeşdir

`Disk > Plaginler > Snapşot bilen deňeşdirmek...` snapşoty şol bir görnüşde soraýar, panelleri ýanaşyk goýýar we *Sinhronlamak* penjiresini açýar: snapşot bilen häzirki ýagdaýyň arasynda tapawutlanýan her bir faýl, iki agajyň hem iň aşagyna çenli. Ondaky `F5`, `Bukjalary deňeşdirmek` içindäki ýaly, saýlanan tarapy beýleki tarapa göçürýär.

## Faýlyň wersiýalary

Faýlyň sag düwme menýusyndaky (*Plaginler* bölüminde) *Bu faýlyň wersiýalary* şol faýlyň nusgasyny saklaýan her bir snapşotdaky nusgasyny iň täzesinden başlap sanawlaýar. Olaryň ölçegleri we seneleri haýsylarynyň tapawutlanýandygyny görkezýär. `F3` birini görkezýär, `F5` ony yzyna göçürýär, `..` bolsa bukja gaýdyp barýar.

## Hiç zat tapylmasa

- Bukja snapşotsyz faýl ulgamynda ýerleşýär (ext4, LVM snapşotlarysyz XFS): görkezere hiç zat ýok.
- Snapşotlar root-a degişli. openSUSE-de `/.snapshots` diňe root tarapyndan okalyp bilner we plagin hiç zat tapmazlygyň ýerine şony aýdýar. Olary görmek üçin Navigator-y root hökmünde işlediň ýa-da ulanyjyňyza snapşotlary okamaga rugsat beriň.
- ZFS snapşotlary içine seredilmezden ady boýunça sanawlanýar, şonuň üçin bukja peýda bolmazyndan öň alnan snapşot diňe siz ony açanyňyzda belli bolýar.
