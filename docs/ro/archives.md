# Arhive

Navigator arată o arhivă ca pe un director: `Enter` pe un fișier zip sau tar intră în el, iar fișierele din el pot fi
vizualizate și copiate afară ca oricare altele. Această pagină este despre deschiderea, crearea și dezarhivarea
arhivelor.

## Deschiderea unei arhive

![Un fișier zip deschis într-un panou în vederea detaliată: directoarele și fișierele lui cu mărimea, mărimea comprimată, raportul și data, plus mărimea comprimată și raportul fișierului de sub cursor](shots/open-archive.svg)

`Enter` sau `Ctrl+PgDn` pe o arhivă intră în ea; `..` din vârful ei iese înapoi. `Enter` recunoaște o arhivă după
nume: `.zip`, `.tar.gz`, `.7z`, `.deb` și altele asemenea. *Fișier > Arhivă > Deschidere arhivă*, sau `Ctrl+PgDn`,
deschide fișierul de sub cursor ca arhivă oricare i-ar fi numele; așa se poate privi în interiorul unei biblioteci
statice (`.a`) sau al unui AppImage, pe care `Enter` l-ar rula. Cu opțiunea *ENTER deschide arhiva* debifată pe
pagina [Panouri de fișiere](settings.md#panouri-de-fișiere) a setărilor, doar `Ctrl+PgDn` o face.

Înăuntru, `F5` copiază fișierele afară. Acolo unde formatul poate fi modificat, `F8` șterge fișiere și se pot și
copia fișiere înăuntru. Vederea detaliată arată mărimea comprimată a fiecărui fișier și cât de mult a fost comprimat.

| Format | De ce are nevoie | Poate fi modificat |
|---|---|---|
| ZIP, TAR și TAR comprimat cu gzip, bzip2 sau xz | Nimic | Da |
| Un singur fișier comprimat cu gzip, bzip2, xz sau lzma | Nimic | Doar acel fișier |
| TAR sau un singur fișier comprimat cu zstd | Programul `zstd`, înainte de Python 3.14 | Da; un singur fișier, doar acel fișier |
| 7Z | 7-Zip (`7z`, `7zz` sau `7za`) | Da |
| RAR | `unrar`, sau `7z` ori `7zz` din 7-Zip | Doar cu `rar` de la RARLAB |
| Pachete Debian și RPM, CPIO, biblioteci statice (`.a`) | Nimic | Nu |
| Imagini SquashFS și AppImage-uri | `unsquashfs`, din squashfs-tools | Nu |

Când lipsește un program, `Enter` spune ce trebuie instalat în loc să ruleze fișierul. O arhivă cu parolă o cere.

## Testarea unei arhive

*Fișier > Arhivă > Testare arhivă*, în interiorul unei arhive, citește în întregime fișierele selectate și îl
verifică pe fiecare, sau întreaga arhivă când cursorul este pe `..` și nu e marcat nimic. Un fișier care nu trece
verificarea este numit. Opțiunea *Doar test* din caseta [Extragere fișiere](#extragerea-fișierelor) face același lucru din
afară.

## Crearea unei arhive

`Shift+F1` sau *Fișier > Arhivă > Creare arhivă* împachetează selecția într-o arhivă nouă.

![Caseta Creare arhivă: numele arhivei, tipul ei, compresia și trei opțiuni](shots/create-archive.svg)

- *Arhivare în* este numele arhivei. Linia propune directorul celuilalt panou; un nume fără director creează arhiva
  în cel curent. *Arbore* alege directorul dintr-un arbore. Dacă arhiva există deja, sunteți întrebat dacă să se
  adauge la ea sau s-o înlocuiască.
- *Tip arhivă* alege formatul. Terminația numelui urmează tipul, iar tastarea unei terminații alege tipul. Un tip care
  are nevoie de un program pe care nu îl aveți instalat apare estompat, iar linia de deasupra butoanelor spune care.
- *Compresie* schimbă timp pe mărime, de la *Fără* la *Ultra*. Nivelurile pe care un format nu le are apar
  estompate; un TAR simplu nu are niciunul.
- *Parolă* criptează arhiva. Este disponibilă pentru ZIP și 7Z când 7-Zip este instalat, precum și pentru RAR. Vi se
  cere s-o tastați a doua oară.

Opțiuni:

- *Stocare căi* păstrează în arhivă directoarele fiecărui fișier, nu doar numele lui.
- *Mutarea fișierelor* șterge fișierele după ce au ajuns în arhivă.
- *Urmărire legături* împachetează ceea ce indică o legătură, nu legătura însăși.

## Extragerea fișierelor

![Caseta Extragere fișiere: unde se extrage, Extragere cu căi bifată, Doar test și butoanele OK, Anulare, Arbore și Ajutor](shots/extract.svg)

`Shift+F2` pe o arhivă, sau *Fișier > Arhivă > Extragere arhivă*, o dezarhivează în directorul pe care îl indicați.
În interiorul unei arhive, *Extragere în* dezarhivează selecția.

- *Extragere cu căi* creează directoarele arhivei. Fără ea, fiecare fișier ajunge direct în directorul destinație.
- *Doar test* verifică arhiva pentru erori și nu scrie nimic.

*Arbore* alege directorul destinație dintr-un arbore.
