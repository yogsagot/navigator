# Kopjet e çastit

Shtojca e kopjeve të çastit tregon versione të mëparshme të një dosjeje ose të një skedari, nga kopjet e çastit që sistemi juaj i skedarëve i mban tashmë:

| Lloji | Nga vijnë |
|---|---|
| snapper | Kopjet e çastit Btrfs të bëra nga snapper (openSUSE, Fedora dhe të tjerë), me datat dhe përshkrimet e tyre |
| Timeshift | Kopjet e çastit të Timeshift, në modalitetin Btrfs dhe në modalitetin rsync (edhe në një disk tjetër) |
| ZFS | Kopjet e çastit të një grupi të dhënash ZFS |
| `.snapshot` | Kopjet e çastit që ofron një NetApp ose një server tjetër skedarësh nëpërmjet NFS ose SMB |

Asgjë nuk ndryshohet: kopjet e çastit vetëm lexohen, dhe rikthimi i diçkaje është një kopjim i zakonshëm.

## Versionet e mëparshme

`Disku > Shtojcat > Versionet e mëparshme...` liston kopjet e çastit që përmbajnë dosjen e panelit aktiv, nga më e reja, sipas datës, llojit, emrit dhe përshkrimit. Një kopje çasti e bërë para se të ekzistonte dosja tregon *(nuk ishte atëherë)*. Zgjidhni një: paneli aktiv shkon te dosja siç ishte në atë kopje çasti, dhe paneli tjetër te dosja siç është tani. Për të rikthyer një skedar, kopjojeni në anën tjetër me `F5`.

Kur paneli është tashmë brenda një kopjeje çasti, lista fillon me *Versioni aktual*, që e kthen te dosja siç është tani.

## Krahaso me kopjen e çastit

`Disku > Shtojcat > Krahaso me kopjen e çastit...` kërkon një kopje çasti në të njëjtën mënyrë, i vendos panelet krah për krah dhe hap dritaren *Sinkronizo*: çdo skedar që ndryshon midis kopjes së çastit dhe tani, deri në thellësi të të dyja pemëve. `F5` e saj kopjon anën e zgjedhur në tjetrën, si te `Krahaso dosjet`.

## Versionet e një skedari

*Versionet e këtij skedari*, në menynë e klikimit të djathtë të një skedari (nën *Shtojcat*), liston kopjen e atij skedari në çdo kopje çasti që e ka, nga më e reja. Madhësitë dhe datat e tyre tregojnë cilat ndryshojnë. `F3` e shfaq njërën, `F5` e kopjon mbrapsht, dhe `..` kthehet te dosja.

## Kur nuk gjendet asgjë

- Dosja është në një sistem skedarësh pa kopje çasti (ext4, XFS pa kopje çasti LVM): nuk ka asgjë për të treguar.
- Kopjet e çastit i përkasin përdoruesit root. Në openSUSE, `/.snapshots` mund ta lexojë vetëm root, dhe shtojca e thotë këtë në vend që të mos gjejë asgjë. Ekzekutoni Navigator si root, ose lejojeni përdoruesin tuaj t'i lexojë kopjet e çastit, për t'i parë.
- Kopjet e çastit ZFS listohen sipas emrit pa u parë brenda tyre, kështu që një kopje çasti e bërë para se të ekzistonte dosja zbulohet vetëm kur e hapni.
