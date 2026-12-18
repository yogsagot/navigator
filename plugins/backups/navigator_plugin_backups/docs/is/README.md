# Afrit

Viðbótin backups opnar geymslur [restic](https://restic.net) og [BorgBackup](https://www.borgbackup.org) í spjaldi.
Skyndimyndir geymslu eru sýndar sem möppur, og í hverri er það sem hún vistaði. `F3` sýnir skrá eins og hún var þá, og
`F5` afritar skrár og möppur út á hitt spjaldið: þú getur endurheimt bara það sem þú þarft án þess að endurheimta alla
skyndimyndina. Engu í geymslu er hægt að breyta héðan.

Viðbótin keyrir `restic` eða `borg` sjálf, svo það sem þú notar verður að vera uppsett. Vanti skipun er valmyndarfærsla
hennar grá og segir hvað þarf að setja upp.

## Geymsla opnuð

- `Tól > Tenging > restic-geymsla...` eða `borg-geymsla...`, eða sömu færslur undir *Tenging* í lista `Alt+F1`/`Alt+F2`.
  Sláðu inn geymsluna eins og þú myndir gefa tólinu hana: möppu eins og `/srv/backup`, eða fjargeymslu eins og
  `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` eða `ssh://ann@nas/./borg`.
- Á möppu geymslu í spjaldi, *Viðbætur > Opna sem afritageymslu* í hægrismellivalmyndinni.

`Alt+H` (Aftengja) lokar henni, eins og hverri tengingu.

## Hvað er sýnt

| Hvar | Hvað |
|---|---|
| Rótin | restic: hver skyndimynd, nefnd eftir því hvenær hún var tekin og stuttu auðkenni hennar (`2026-12-08_101500_ab12cd34`). borg: hver safnskrá undir eigin nafni |
| Inni í skyndimynd | Skrárnar og möppurnar sem hún vistaði, með stærðum, tímum og heimildum; tenglar sýna hvert þeir bentu |

restic sýnir eina möppu í einu, svo jafnvel risastór skyndimynd opnast fljótt. borg getur aðeins sýnt safnskrá í heilu
lagi, svo fyrsta skrefið inn í borg-safnskrá les öll skráarheiti hennar (einu sinni: listinn er geymdur). Stór safnskrá
getur tekið sinn tíma.

`F3` sækir alla skrána fyrst, því hvorugt tólið getur lesið hluta skráar.

## Lykilorð

Þegar geymslan er dulkóðuð biður Navigator um lykilorð hennar (borg kallar það lykilfrasa), og *Vista í lyklakippu*
geymir það í lyklakippu skjáborðsins. Það berst tólinu gegnum umhverfi þess (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`),
aldrei á skipanalínu sem önnur forrit gætu séð.

Ef umhverfið þitt gefur tólinu nú þegar lykilorðið (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` og þess háttar) er ekki spurt um neitt.

Viðbótin les restic-geymslur án þess að læsa þeim (`--no-lock`), svo hún getur flett í þeim meðan afritun er í gangi.
Fyrir borg er skipanalína 1.x notuð.
