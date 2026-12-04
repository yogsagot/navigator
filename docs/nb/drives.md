# Andre steder enn disken

Et panel kan vise mer enn mappene på disken din. Uansett hvor det er, vises, redigeres, kopieres og slettes filer på
samme måte.

## Arkiver

`Enter` på et arkiv, for eksempel en zip- eller tar-fil, går inn i det som om det var en mappe. Kopier filer ut av
det, eller inn i det, med `F5`. [Arkiver](archives.md) tar for seg å lage og pakke ut.

## Servere, containere og enheter

*Verktøy > Kobling* åpner et panel på en annen maskin eller tjeneste. Hver oppføring husker en liste over
tilkoblingene du har gjort, slik at du kan koble til igjen; [Tilkoblinger](connections.md) beskriver boksen.

| Oppføring | Hva den når |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | En server over SSH |
| *FTP* | En FTP- eller FTPS-server |
| *SMB* | En Windows-deling |
| *S3* | En bøtte i S3 eller en kompatibel tjeneste |
| *Docker-container*, *Podman-container* | Filene inni en container som kjører |
| *Android-enhet* | En telefon eller et nettbrett, over `adb` |
| *rclone-fjern* | Hvilken som helst fjern som er satt opp i `rclone`, for eksempel Google Drive eller Dropbox |
| *GVfs/KIO-kobling* | Det skrivebordet kan nå, for eksempel en telefon over MTP eller en WebDAV-server |

En oppføring er grået ut når programmet den trenger, ikke er installert; verktøytipset navngir programmet.

Du kan også skrive en adresse der en mappe etterspørres, for eksempel `sftp://user@host/dir` eller
`smb://host/share`.

*Verktøy > Eksternt skall* åpner et skall på serveren, i containeren eller på enheten. *Verktøy > Koble fra*,
`Alt+H`, lukker en tilkobling; et panel som viste den, går tilbake til disken.

## Volumer

*Disk > Volumer* lister diskene og de utskiftbare mediene, og monterer, avmonterer og løser dem ut.

![Volumer-vinduet: tre volumer med type, hvor fulle de er, og ledig plass og størrelse](shots/volumes.svg)

### Diskavbilder

`Enter` på et diskavbilde, en `.iso`- eller `.img`-fil, eller *Disk > Monter avbilde* med markøren på ett, monterer
det skrivebeskyttet og åpner det i panelet. *Disk > Avmonter avbilde*, i avbildet eller på det, avmonterer det igjen
og tar panelene som var inni det, tilbake til avbildefilen. Dette krever udisks2, som de fleste skrivebord kjører;
*ENTER monterer diskavbilder* på siden [Filpaneler](settings.md#filpaneler) i innstillingene slår `Enter`s del av
dette av.

## Papirkurven

![Papirkurven i et panel: en mappe og fire filer som ble slettet, og hvor den under markøren kom fra og når den ble slettet](shots/trash.svg)

`F8` flytter filer på disken til papirkurven i stedet for å slette dem, når *F8 flytter til papirkurven* er avmerket
på siden [Filpaneler](settings.md#filpaneler) i innstillingene. Boksen [Slett](file-operations.md#slett) har da
*Flytt til papirkurven* avmerket; fjern merket for å slette filene for godt. [Angre](file-operations.md#angre),
`Ctrl+Z`, tar den siste flyttingen til papirkurven tilbake.

*Disk > Papirkurv*, eller et dobbeltklikk på søppelspannet, viser filene i papirkurven i det aktive panelet. Linjen
under panelet sier hvor filen under markøren kom fra, og når den ble slettet.

- *Fil > Gjenopprett fra papirkurven* setter de valgte filene tilbake dit de kom fra.
- `F8` der sletter dem for godt.
- `F5` kopierer dem ut, som fra en hvilken som helst mappe.

*Disk > Tøm papirkurven* sletter alt i papirkurven for godt, etter å ha spurt.

## Bokmerker

`Alt+F1` og `Alt+F2` åpner en liste over mapper med bokmerke for venstre og høyre panel, og `Alt+C` for det aktive.
[Bokmerker](bookmarks.md) har listens taster.
