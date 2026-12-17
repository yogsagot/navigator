# Säkerhetskopior

Insticksprogrammet backups öppnar [restic](https://restic.net)- och [BorgBackup](https://www.borgbackup.org)-förråd i
en panel. Ett förråds ögonblicksbilder listas som kataloger, och i var och en finns det som den sparade. `F3` visar en fil
som den var då, och `F5` kopierar ut filer och kataloger till den andra panelen: du kan återställa just det du behöver
utan att återställa hela ögonblicksbilden. Ingenting i ett förråd kan ändras härifrån.

Insticksprogrammet kör `restic` eller `borg` självt, så det du använder måste vara installerat. Ett kommando som saknas
gör dess menyalternativ grått, och alternativet säger vad som ska installeras.

## Öppna ett förråd

- `Verktyg > Länk > restic-förråd...` eller `borg-förråd...`, eller samma alternativ under *Länk* i listan
  `Alt+F1`/`Alt+F2`. Skriv förrådet som du skulle ge det till verktyget: en katalog som `/srv/backup`, eller ett
  fjärrförråd som `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` eller `ssh://ann@nas/./borg`.
- På ett förråds katalog i en panel, högerklicksmenyns *Insticksprogram > Öppna som säkerhetskopieringsförråd*.

`Alt+H` (*Koppla från*) stänger det, som den gör med varje länk.

## Vad som visas

| Var | Vad |
|---|---|
| Roten | restic: varje ögonblicksbild, namngiven efter när den togs och dess korta id (`2026-12-08_101500_ab12cd34`). borg: varje arkiv under sitt eget namn |
| I en ögonblicksbild | Filerna och katalogerna den sparade, med storlekar, tider och behörigheter; länkar visar vart de pekade |

restic listar en katalog i taget, så även en enorm ögonblicksbild öppnas snabbt. borg kan bara lista ett arkiv i sin
helhet, så det första steget in i ett borg-arkiv läser alla dess filnamn (en gång: listan behålls). Ett stort arkiv kan
ta en stund.

`F3` hämtar hela filen först, eftersom inget av verktygen kan läsa en del av en fil.

## Lösenord

När förrådet är krypterat frågar Navigator efter dess lösenord (borg kallar det lösenfras), och *Spara i nyckelring*
behåller det i skrivbordets nyckelring. Det når verktyget genom dess miljö (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`),
aldrig på en kommandorad som andra program skulle kunna se.

Om din miljö redan ger verktyget dess lösenord (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND`
och liknande) frågas ingenting.

Insticksprogrammet läser restic-förråd utan att låsa dem (`--no-lock`), så det kan bläddra medan en säkerhetskopiering
pågår. För borg används kommandoraden för 1.x.
