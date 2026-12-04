# Safnskrár

Navigator sýnir safnskrá sem möppu: `Enter` á zip- eða tar-skrá fer inn í hana, og skrárnar í henni má skoða og
afrita út eins og aðrar. Þessi síða fjallar um að opna, búa til og afþjappa safnskrár.

## Opna safnskrá

![Zip-skrá opnuð í spjaldi í ítarlegu sýninni: möppur hennar og skrár með stærð, þjappaða stærð, hlutfall og dagsetningu, og þjappaða stærð og hlutfall skrárinnar undir bendlinum](shots/open-archive.svg)

`Enter` eða `Ctrl+PgDn` á safnskrá fer inn í hana; `..` efst í henni kemur út aftur. `Enter` þekkir safnskrá á
nafninu: `.zip`, `.tar.gz`, `.7z`, `.deb` og þess háttar. *Skrá > Safnskrá > Opna safnskrá*, eða `Ctrl+PgDn`,
opnar skrána undir bendlinum sem safnskrá hvað sem hún heitir, og þannig er hægt að líta inn í stöðusafn (`.a`),
eða AppImage, sem `Enter` myndi keyra. Sé *ENTER opnar safnskrár* ekki hakað á síðunni [Skráaspjöld](settings.md#skráaspjöld)
í stillingunum, gerir aðeins `Ctrl+PgDn` það.

Inni í henni afritar `F5` skrár út. Þar sem hægt er að breyta sniðinu eyðir `F8` skrám og líka má afrita skrár
inn. Ítarlega sýnin sýnir þjappaða stærð hverrar skráar og hversu mikið hún var þjöppuð.

| Snið | Hverju það þarfnast | Hægt að breyta |
|---|---|---|
| ZIP, TAR, og TAR þjappað með gzip, bzip2 eða xz | Einskis | Já |
| Stök skrá þjöppuð með gzip, bzip2, xz eða lzma | Einskis | Aðeins þeirri einu skrá |
| TAR eða stök skrá þjöppuð með zstd | Forritsins `zstd`, fyrir Python 3.14 | Já; stök skrá, aðeins sú skrá |
| 7Z | 7-Zip (`7z`, `7zz` eða `7za`) | Já |
| RAR | `unrar`, eða `7z` eða `7zz` frá 7-Zip | Aðeins með `rar` frá RARLAB |
| Debian- og RPM-pakkar, CPIO, stöðusöfn (`.a`) | Einskis | Nei |
| SquashFS-myndir og AppImage | `unsquashfs`, úr squashfs-tools | Nei |

Þegar forrit vantar segir `Enter` hvaða forrit á að setja upp í stað þess að keyra skrána. Safnskrá með lykilorði
biður um það.

## Prófa safnskrá

*Skrá > Safnskrá > Prófa safnskrá*, inni í safnskrá, les völdu skrárnar í gegn og athugar hverja, eða alla
safnskrána þegar bendillinn er á `..` og ekkert er merkt. Skrá sem stenst ekki athugunina er nefnd. *Aðeins
prófa* í glugganum [Afþjappa skrár](#afþjappa-skrár) gerir það sama að utan.

## Búa til safnskrá

`Shift+F1`, eða *Skrá > Safnskrá > Búa til safnskrá*, pakkar valinu í nýja safnskrá.

![Gluggi til að búa til safnskrá: nafn safnskrárinnar, gerð hennar, þjöppunin og þrír valkostir](shots/create-archive.svg)

- *Safnskrá í* er nafn safnskrárinnar. Línan opnast á möppu hins spjaldsins; nafn án möppu býr safnskrána til í
  núverandi möppu. *Tré* velur möppuna úr tré. Ef safnskráin er þegar til er spurt hvort bæta eigi við hana eða
  skipta henni út.
- *Gerð safnskrár* velur sniðið. Ending nafnsins fylgir gerðinni, og að skrifa endingu velur gerðina. Gerð sem
  þarfnast forrits sem þú hefur ekki sett upp er grá, og línan fyrir ofan hnappana segir hvaða.
- *Þjöppun* skiptir tíma fyrir stærð, frá *Engin* til *Ultra*. Stig sem sniðið hefur ekki eru grá; venjuleg TAR
  hefur engin.
- *Lykilorð* dulkóðar safnskrána. Það er í boði fyrir ZIP og 7Z þegar 7-Zip er uppsett, og fyrir RAR. Þú ert beðin(n)
  um að slá það inn í annað sinn.

Valkostir:

- *Geyma slóðir* heldur möppum hverrar skráar inni í safnskránni, ekki aðeins nafninu.
- *Færa skrár* eyðir skránum þegar þær eru komnar í safnskrána.
- *Fylgja tengdum* pakkar því sem tengill vísar á, ekki tenglinum sjálfum.

## Afþjappa skrár

![Gluggi til að afþjappa skrár: hvert á að afþjappa, Afþjappa með slóðum hakað, Aðeins prófa og hnapparnir Í lagi, Hætta við, Tré og Hjálp](shots/extract.svg)

`Shift+F2` á safnskrá, eða *Skrá > Safnskrá > Afþjappa safnskrá*, afþjappar hana í möppuna sem þú nefnir. Inni í
safnskrá afþjappar *Afþjappa í* valinu.

- *Afþjappa með slóðum* býr til möppur safnskrárinnar. Án þess fer hver skrá beint í markmöppuna.
- *Aðeins prófa* athugar hvort villur eru í safnskránni og skrifar ekkert.

*Tré* velur markmöppuna úr tré.
