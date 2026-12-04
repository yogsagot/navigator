# Mjesta osim diska

Ploča može prikazivati više od mapa vašeg diska. Gdje god bila, datoteke se pregledavaju, uređuju, kopiraju i
brišu na isti način.

## Arhive

`Enter` na arhivi, na primjer zip ili tar datoteci, ulazi u nju kao da je mapa. Datoteke iz nje, ili u nju,
kopirajte tipkom `F5`. Stvaranje i raspakiravanje opisuje [Arhive](archives.md).

## Poslužitelji, kontejneri i uređaji

*Alati > Veza* otvara ploču na drugom računalu ili usluzi. Svaka stavka čuva popis veza koje ste ostvarili, radi
ponovnog spajanja; njezin okvir opisuje [Veze](connections.md).

| Stavka | Što dohvaća |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Poslužitelj preko SSH-a |
| *FTP* | FTP ili FTPS poslužitelj |
| *SMB* | Windows dijeljenje |
| *S3* | Bucket u S3 ili kompatibilnoj usluzi |
| *Docker kontejner*, *Podman kontejner* | Datoteke unutar pokrenutog kontejnera |
| *Android uređaj* | Telefon ili tablet, preko `adb` |
| *rclone udaljeno* | Bilo koji udaljeni izvor postavljen u `rclone`, na primjer Google Drive ili Dropbox |
| *GVfs/KIO veza* | Sve što radna površina može dosegnuti, na primjer telefon preko MTP-a ili WebDAV poslužitelj |

Stavka je siva kad program koji joj treba nije instaliran; njezin opis navodi taj program.

Adresu možete i upisati ondje gdje se traži mapa, na primjer `sftp://user@host/dir` ili `smb://host/share`.

*Alati > Udaljena ljuska* otvara ljusku na poslužitelju, u kontejneru ili na uređaju. *Alati > Prekini vezu*,
`Alt+H`, zatvara vezu; ploča koja ju je prikazivala vraća se na disk.

## Volumeni

*Disk > Volumeni* navodi diskove i izmjenjive medije te ih montira, odmontira i izbacuje.

![Prozor Volumeni: tri volumena s vrstom, popunjenošću, slobodnim prostorom i veličinom](shots/volumes.svg)

### Slike diskova

`Enter` na slici diska, datoteci `.iso` ili `.img`, ili *Disk > Montiraj sliku* s pokazivačem na njoj, montira je
samo za čitanje i otvara u ploči. *Disk > Odmontiraj sliku*, u slici ili na njoj, ponovno je odmontira i vraća
ploče koje su bile unutar nje na datoteku slike. Za to je potreban udisks2, koji pokreće većina radnih površina;
*ENTER montira slike diska* na stranici [Ploče datoteka](settings.md#ploče-datoteka) u postavkama isključuje dio
koji se odnosi na `Enter`.

## Smeće

![Smeće u ploči: mapa i četiri izbrisane datoteke te odakle je datoteka ispod pokazivača došla i kada je izbrisana](shots/trash.svg)

`F8` premješta datoteke na disku u Smeće umjesto da ih briše kad je na stranici
[Ploče datoteka](settings.md#ploče-datoteka) u postavkama označeno *F8 premješta u smeće*. Okvir
[Brisanje](file-operations.md#brisanje) tada ima označeno *Premjesti u smeće*; uklonite oznaku da biste datoteke
izbrisali zauvijek. [Poništavanje](file-operations.md#poništavanje), `Ctrl+Z`, vraća posljednje premještanje u Smeće.

*Disk > Smeće*, ili dvostruki klik na kantu za smeće, prikazuje datoteke iz Smeća u aktivnoj ploči. Redak ispod
ploče govori odakle je datoteka ispod pokazivača došla i kada je izbrisana.

- *Datoteka > Vrati iz smeća* vraća odabrane datoteke onamo odakle su došle.
- `F8` ondje ih briše zauvijek.
- `F5` ih kopira van, kao iz bilo koje mape.

*Disk > Isprazni smeće* briše sve iz Smeća zauvijek, nakon pitanja.

## Knjižne oznake

`Alt+F1` i `Alt+F2` otvaraju popis knjižnih oznaka mapa za lijevu i desnu ploču, a `Alt+C` za aktivnu.
[Knjižne oznake](bookmarks.md) navode tipke popisa.
