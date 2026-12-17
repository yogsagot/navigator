# Rezervat

Shtojca backups hap depo [restic](https://restic.net) dhe [BorgBackup](https://www.borgbackup.org) në një panel.
Kopjet e çastit të një depoje shfaqen si dosje, dhe brenda secilës është ajo që ajo ruajti. `F3` shfaq një skedar
ashtu siç ishte atëherë, dhe `F5` kopjon skedarë dhe dosje jashtë në panelin tjetër: mund të riktheni vetëm atë që
ju duhet pa rikthyer gjithë kopjen e çastit. Asgjë në një depo nuk mund të ndryshohet nga këtu.

Shtojca e nis vetë `restic` ose `borg`, ndaj ai që përdorni duhet të jetë i instaluar. Një komandë që mungon e bën
gri zërin e saj të menysë, i cili tregon çfarë të instaloni.

## Hapja e një depoje

- `Mjetet > Lidhje > Depo restic...` ose `Depo borg...`, ose të njëjtët zëra nën *Lidhja* në listën
  `Alt+F1`/`Alt+F2`. Shkruajeni depon ashtu siç do t'ia jepnit mjetit: një dosje si `/srv/backup`, ose një depo të
  largët si `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` ose `ssh://ann@nas/./borg`.
- Mbi dosjen e një depoje në panel, zëri *Shtojcat > Hap si depo rezervë* i menysë së klikimit të djathtë.

`Alt+H` (*Shkëputu*) e mbyll, ashtu si çdo lidhje.

## Çfarë shfaqet

| Ku | Çfarë |
|---|---|
| Rrënja | restic: çdo kopje çasti, e emërtuar sipas kohës kur u bë dhe id-së së saj të shkurtër (`2026-12-08_101500_ab12cd34`). borg: çdo arkiv me emrin e vet |
| Brenda një kopjeje çasti | Skedarët dhe dosjet që ajo ruajti, me madhësitë, kohët dhe lejet e tyre; lidhjet tregojnë se ku drejtonin |

restic liston një dosje në një kohë, ndaj edhe një kopje çasti shumë e madhe hapet shpejt. borg mund ta listojë një
arkiv vetëm të tërë, ndaj hyrja e parë në një arkiv borg lexon të gjithë emrat e skedarëve të tij (një herë: lista
ruhet). Një arkiv i madh mund të zgjasë pak.

`F3` e merr së pari të gjithë skedarin, sepse asnjëri mjet nuk mund të lexojë një pjesë të skedarit.

## Fjalëkalimet

Kur depoja është e enkriptuar, Navigator kërkon fjalëkalimin e saj (borg e quan frazëkalim), dhe *Ruaje në mbajtësen
e çelësave* e mban atë në mbajtësen e çelësave të desktopit. Ai i arrin mjetit përmes mjedisit të tij
(`RESTIC_PASSWORD`, `BORG_PASSPHRASE`), kurrë në një rresht komandash që mund ta shohin programe të tjera.

Nëse mjedisi juaj ia jep tashmë mjetit fjalëkalimin (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` e të ngjashme), nuk pyetet asgjë.

Shtojca i lexon depot restic pa i kyçur (`--no-lock`), ndaj mund t'i shfletojë edhe ndërsa po bëhet një rezervë. Për
borg përdoret rreshti i komandave i versionit 1.x.
