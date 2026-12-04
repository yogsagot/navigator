# Alte locuri decât discul

Un panou poate afișa mai mult decât directoarele discului dumneavoastră. Oriunde s-ar afla, fișierele sunt
vizualizate, editate, copiate și șterse în același fel.

## Arhive

`Enter` pe o arhivă, de exemplu un fișier zip sau tar, intră în ea ca într-un director. Copiați fișiere din ea sau
în ea cu `F5`. [Arhive](archives.md) descrie crearea și extragerea.

## Servere, containere și dispozitive

*Utilitare > Legătură* deschide un panou pe o altă mașină sau un alt serviciu. Fiecare intrare păstrează o listă a
conexiunilor pe care le-ați făcut, pentru reconectare; [Conexiuni](connections.md) descrie caseta ei.

| Intrare | Ce accesează |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Un server prin SSH |
| *FTP* | Un server FTP sau FTPS |
| *SMB* | O partajare Windows |
| *S3* | Un bucket în S3 sau într-un serviciu compatibil |
| *Container Docker*, *Container Podman* | Fișierele dintr-un container care rulează |
| *Dispozitiv Android* | Un telefon sau o tabletă, prin `adb` |
| *Distanță rclone* | Orice locație la distanță configurată în `rclone`, cum ar fi Google Drive sau Dropbox |
| *Legătură GVfs/KIO* | Orice poate accesa desktopul, de exemplu un telefon prin MTP sau un server WebDAV |

O intrare este afișată în gri când programul de care are nevoie nu este instalat; indicația ei numește programul.

Puteți tasta și o adresă acolo unde se cere un director, de exemplu `sftp://user@host/dir` sau
`smb://host/share`.

*Utilitare > Shell la distanță* deschide un shell pe server, în container sau pe dispozitiv. *Utilitare >
Deconectare*, `Alt+H`, închide o conexiune; un panou care o afișa revine pe disc.

## Volume

*Disc > Volume* listează discurile și mediile amovibile și le montează, demontează și scoate.

![Fereastra Volume: trei volume cu tipul lor, cât de pline sunt, spațiul liber și mărimea](shots/volumes.svg)

### Imagini de disc

`Enter` pe o imagine de disc, un fișier `.iso` sau `.img`, sau *Disc > Montare imagine* cu cursorul pe una, o
montează doar pentru citire și o deschide în panou. *Disc > Demontare imagine*, în imagine sau pe ea, o demontează
din nou și readuce panourile care erau în ea la fișierul imagine. Pentru aceasta este nevoie de udisks2, pe care
îl rulează majoritatea desktopurilor; *ENTER montează imagini disc* pe pagina
[Panouri de fișiere](settings.md#panouri-de-fișiere) a setărilor dezactivează partea care îi revine lui `Enter`.

## Coșul

![Coșul într-un panou: un director și patru fișiere care au fost șterse, și de unde provine cel de sub cursor și când a fost șters](shots/trash.svg)

`F8` mută fișierele de pe disc în Coș în loc să le șteargă, când *F8 mută la coș* este bifată pe pagina
[Panouri de fișiere](settings.md#panouri-de-fișiere) a setărilor. Caseta [Ștergere](file-operations.md#ștergere) are atunci
bifată opțiunea *Mutare la coș*; debifați-o pentru a șterge fișierele definitiv.
[Anularea](file-operations.md#anulare), `Ctrl+Z`, anulează ultima mutare în Coș.

*Disc > Coș*, sau un dublu clic pe coșul de gunoi, afișează în panoul activ fișierele din Coș. Rândul de sub panou
spune de unde provine fișierul de sub cursor și când a fost șters.

- *Fișier > Restaurare din coș* pune fișierele selectate înapoi de unde au venit.
- `F8` acolo le șterge definitiv.
- `F5` le copiază în afară, ca din orice director.

*Disc > Golire coș* șterge definitiv tot ce se află în Coș, după ce cere confirmare.

## Marcaje

`Alt+F1` și `Alt+F2` deschid o listă de directoare marcate pentru panoul stâng și pentru cel drept, iar `Alt+C`
pentru cel activ. [Marcaje](bookmarks.md) prezintă tastele listei.
