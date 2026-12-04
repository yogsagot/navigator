# Andre steder end disken

Et panel kan vise mere end mapperne på din disk. Uanset hvor det er, vises, redigeres, kopieres og slettes filer på
samme måde.

## Arkiver

`Enter` på et arkiv, fx en zip- eller tar-fil, går ind i det, som var det en mappe. Kopiér filer ud af det eller
ind i det med `F5`. [Arkiver](archives.md) beskriver oprettelse og udpakning.

## Servere, containere og enheder

*Værktøjer > Link* åbner et panel på en anden maskine eller tjeneste. Hvert punkt gemmer en liste over de
forbindelser, du har oprettet, så du kan forbinde igen; [Forbindelser](connections.md) beskriver dets boks.

| Punkt | Hvad det når |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | En server over SSH |
| *FTP* | En FTP- eller FTPS-server |
| *SMB* | En Windows-deling |
| *S3* | En bucket i S3 eller en kompatibel tjeneste |
| *Docker-container*, *Podman-container* | Filerne inde i en kørende container |
| *Android-enhed* | En telefon eller tablet, over `adb` |
| *rclone-fjern* | Ethvert fjernlager, der er sat op i `rclone`, fx Google Drive eller Dropbox |
| *GVfs/KIO-link* | Alt, skrivebordet kan nå, fx en telefon over MTP eller en WebDAV-server |

Et punkt er gråt, når det program, det kræver, ikke er installeret; dets værktøjstip nævner programmet.

Du kan også skrive en adresse, hvor der bedes om en mappe, fx `sftp://user@host/dir` eller `smb://host/share`.

*Værktøjer > Fjernskal* åbner et skal på serveren, i containeren eller på enheden. *Værktøjer > Afbryd forbindelse*,
`Alt+H`, lukker en forbindelse; et panel, der viste den, går tilbage til disken.

## Drev

*Disk > Drev* viser diskene og de flytbare medier og monterer, afmonterer og skubber dem ud.

![Vinduet Drev: tre drev med deres type, hvor fulde de er, og deres ledige plads og størrelse](shots/volumes.svg)

### Diskaftryk

`Enter` på et diskaftryk, en `.iso`- eller `.img`-fil, eller *Disk > Montér aftryk* med markøren på et, monterer det
skrivebeskyttet og åbner det i panelet. *Disk > Afmontér aftryk*, i aftrykket eller på det, afmonterer det igen og
sender de paneler, der var inde i det, tilbage til aftryksfilen. Det kræver udisks2, som de fleste skriveborde
kører; *ENTER monterer diskaftryk* på siden [Filpaneler](settings.md#filpaneler) i indstillingerne slår `Enter`s
del fra.

## Papirkurven

![Papirkurven i et panel: en mappe og fire filer, der blev slettet, og hvor den under markøren kom fra, og hvornår den blev slettet](shots/trash.svg)

`F8` flytter filer på disken til papirkurven i stedet for at slette dem, når *F8 flytter til papirkurven* er
afkrydset på siden [Filpaneler](settings.md#filpaneler) i indstillingerne. Boksen [Slet](file-operations.md#slet)
har så *Flyt til papirkurven* afkrydset; fjern krydset for at slette filerne for altid.
[Fortryd](file-operations.md#fortryd), `Ctrl+Z`, tager den seneste flytning til papirkurven tilbage.

*Disk > Papirkurv*, eller et dobbeltklik på papirkurven, viser filerne i papirkurven i det aktive panel. Linjen
under panelet siger, hvor filen under markøren kom fra, og hvornår den blev slettet.

- *Fil > Gendan fra papirkurven* lægger de valgte filer tilbage, hvor de kom fra.
- `F8` dér sletter dem for altid.
- `F5` kopierer dem ud, som fra enhver mappe.

*Disk > Tøm papirkurven* sletter alt i papirkurven for altid, efter at have spurgt.

## Bogmærker

`Alt+F1` og `Alt+F2` åbner en liste over mapper med bogmærker for det venstre og det højre panel, og `Alt+C` for
det aktive. [Bogmærker](bookmarks.md) har listens taster.
