# Merkimiðar

Merkimiðaviðbótin gerir þér kleift að setja merkimiða með eigin orðum ("vinna", "reikningar", "til lestrar") á skrár og
möppur og finna þær aftur eftir merkimiða. Merkimiðarnir eru þeir sömu og Dolphin frá KDE notar: þeir eru geymdir með
hverri skrá í útvíkkaða eigindinu `user.xdg.tags`, svo merkimiði sem settur er í Navigator sést í Dolphin og öfugt, og
þeir fylgja skránni þegar hún er afrituð eða færð á disk af sömu gerð.

## Að sjá merkimiða

- Merkt nafn hefur `•` á eftir sér í spjöldunum.
- Glugginn *Dálkastillingar* (`Alt+K`) hefur dálkinn *Merkimiðar...* fyrir nákvæmu sýnina, óvirkan í fyrstu, sem sýnir
  merkimiða hverrar skrár.
- `Alt+B` (röð) býður *eftir merkimiðum*: merktar skrár fyrst, flokkaðar eftir merkimiðum sínum, ómerktar síðast.

## Að setja merkimiða

Veldu skrárnar (eða settu bendilinn á eina) og veldu `Tól > Viðbætur > Merkimiðar > Setja merkimiða...`, eða
*Merkimiðar...* í hægrismellivalmynd spjaldsins (undir *Viðbætur*). Glugginn sýnir merkimiðana sem allar skrárnar eiga
sameiginlega, aðskilda með kommum. Breyttu þeim og ýttu á `Enter`:

- merkimiði sem þú bætir við er settur á hverja valda skrá;
- merkimiði sem þú fjarlægir er tekinn af hverri valinni skrá;
- aðrir merkimiðar hverrar skrár eru látnir óhreyfðir.

Að tæma línuna tekur sameiginlegu merkimiðana af. Merkimiði getur ekki innihaldið kommu.

Merkimiðar eru skrifaðir eins og skráaeigindi (`Alt+E`), svo viðbót sem verndar skrárnar þínar getur hafnað því, og
*Sem root* er boðið þar sem þig skortir heimild. `Skrá > Afturkalla` (`Ctrl+Z`) setur merkimiðana aftur eins og þeir
voru.

## Að finna eftir merkimiða

`Tól > Viðbætur > Merkimiðar > Finna eftir merkimiða...` biður um merkimiða og sýnir hverja skrá og möppu undir möppu
spjaldsins sem hefur hann, óháð há- og lágstöfum (`Red` finnur `red`). Listinn er leitarniðurstöðulisti: vinndu með
skrárnar eins og í hvaða spjaldi sem er, og `..` fer aftur til baka.

## Hvar merkimiðar virka

Aðeins á skrám á diski þessarar tölvu, og aðeins þar sem skráakerfið geymir útvíkkuð eigindi. Algeng skráakerfi Linux
gera það (ext4, Btrfs, XFS, og tmpfs á nýlegum kjörnum); FAT- og exFAT-drif gera það ekki, og sum netsameignardrif ekki
heldur. Skrá þar hefur einfaldlega enga merkimiða. Safnskrár og fjartengd spjöld hafa enga heldur.
