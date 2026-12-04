# Andra platser än disken

En panel kan visa mer än katalogerna på din disk. Var den än är visas, redigeras, kopieras och tas filer bort på
samma sätt.

## Arkiv

`Enter` på ett arkiv, till exempel en zip- eller tar-fil, går in i det som om det vore en katalog. Kopiera filer
ut ur det, eller in i det, med `F5`. [Arkiv](archives.md) beskriver hur du skapar och packar upp.

## Servrar, containrar och enheter

*Verktyg > Länk* öppnar en panel på en annan dator eller tjänst. Varje post har en lista över de anslutningar du
har gjort, så att du kan ansluta igen; [Anslutningar](connections.md) beskriver dess dialogruta.

| Post | Vad den når |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | En server via SSH |
| *FTP* | En FTP- eller FTPS-server |
| *SMB* | En Windows-utdelning |
| *S3* | En bucket i S3 eller en kompatibel tjänst |
| *Docker-container*, *Podman-container* | Filerna inuti en container som körs |
| *Android-enhet* | En telefon eller surfplatta, via `adb` |
| *rclone-fjärr* | Valfri fjärrplats som ställts in i `rclone`, till exempel Google Drive eller Dropbox |
| *GVfs/KIO-länk* | Allt som skrivbordet kan nå, till exempel en telefon via MTP eller en WebDAV-server |

En post är nedtonad när programmet den behöver inte är installerat; dess verktygstips anger programmet.

Du kan också skriva en adress där en katalog efterfrågas, till exempel `sftp://user@host/dir` eller
`smb://host/share`.

*Verktyg > Fjärrskal* öppnar ett skal på servern, i containern eller på enheten. *Verktyg > Koppla från*,
`Alt+H`, stänger en anslutning; en panel som visade den går tillbaka till disken.

## Volymer

*Disk > Volymer* listar diskarna och de flyttbara medierna, och monterar, avmonterar och matar ut dem.

![Fönstret Volymer: tre volymer med sin typ, hur fulla de är, och deras lediga utrymme och storlek](shots/volumes.svg)

### Diskavbilder

`Enter` på en diskavbild, en `.iso`- eller `.img`-fil, eller *Disk > Montera avbild* med markören på en, monterar
den skrivskyddad och öppnar den i panelen. *Disk > Avmontera avbild*, i avbilden eller på den, avmonterar den igen
och för tillbaka de paneler som var inuti den till avbildsfilen. Det kräver udisks2, som de flesta skrivbord kör;
*ENTER monterar skivavbilder* på sidan [Filpaneler](settings.md#filpaneler) i inställningarna stänger av
`Enter`s del.

## Papperskorgen

![Papperskorgen i en panel: en katalog och fyra filer som raderats, och varifrån den under markören kom och när den togs bort](shots/trash.svg)

`F8` flyttar filer på disken till papperskorgen i stället för att radera dem när *F8 flyttar till papperskorgen*
är ikryssad på sidan [Filpaneler](settings.md#filpaneler) i inställningarna. Dialogrutan
[Radera](file-operations.md#ta-bort) har då *Flytta till papperskorgen* ikryssad; kryssa ur den för att radera
filerna för gott. [Ångra](file-operations.md#ångra), `Ctrl+Z`, tar tillbaka den senaste flytten till papperskorgen.

*Disk > Papperskorg*, eller ett dubbelklick på papperskorgen, visar filerna i papperskorgen i den aktiva panelen.
Raden under panelen talar om varifrån filen under markören kom och när den raderades.

- *Fil > Återställ från papperskorgen* lägger tillbaka de markerade filerna där de kom ifrån.
- `F8` där raderar dem för gott.
- `F5` kopierar ut dem, som från vilken katalog som helst.

*Disk > Töm papperskorgen* raderar allt i papperskorgen för gott, efter att ha frågat.

## Bokmärken

`Alt+F1` och `Alt+F2` öppnar en lista över bokmärkta kataloger för den vänstra och den högra panelen, och `Alt+C`
för den aktiva. [Bokmärken](bookmarks.md) har listans tangenter.
