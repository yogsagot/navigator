# Musik

Insticksprogrammet music läser taggarna i dina låtar (MP3, FLAC, Ogg, Opus, M4A och andra), visar dem i panelerna,
byter namn på låtar efter dem och redigerar dem.

## I panelerna

Rutan *Kolumninställningar* (`Alt+K`) har, för den detaljerade vyn, *Artist*, *Album*, *Titel*, *Spår* (`3/12`) och
*Längd* (`3:45`), alla av från början. `Alt+B` (sorteringsordning) har *efter album och spår*: efter albumartist, album,
skiva och spår, i den ordning albumet spelas.

Låtarna läses bara medan någon av dessa kolumner visas, eller panelen är sorterad efter album, så en katalog där du
inte använder dem kostar ingenting.

## Byt namn efter taggar

Markera låtar och välj `Verktyg > Insticksprogram > Musiktaggar > Byt namn efter taggar...` (finns även i
`Fil > Namnbytesverktyg`). Det öppnar rutan för massnamnbyte (`Alt+A`) med varje låts taggar som fält i namnmasken,
med början i `[F:track] - [F:title]`: `track01.mp3` blir `01 - Hells Bells.mp3`. Ändra masken som du vill:

| Fält | Vad det sätter in |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Artisten, albumets artist |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albumet, låtens titel, dess genre |
| `[F:track]`, `[F:disc]` | Spårnumret, två siffror brett (`03`); skivnumret |
| `[F:year]` | Året |

Ett `/` i en tagg (`AC/DC`) blir `_`, och en låt utan en tagg lämnar det fältet tomt. Allt som rutan gör finns där:
förhandsvisningen av varje nytt namn, kontrollerna och `Ctrl+Z`.

## Redigera taggar

`Verktyg > Insticksprogram > Musiktaggar > Redigera taggar...`, eller *Musik: redigera taggar...* i en låts
högerklicksmeny (under *Insticksprogram*), visar titel, artist, album, albumartist, år, spår, skiva och genre. Med
flera låtar markerade visar ett fält det som alla har, och är tomt där de skiljer sig åt: bara de fält du ändrar
skrivs, till varje markerad låt. Att tömma ett fält som alla hade tar bort den taggen.

Låtarna skrivs i en separat tråd, med en förloppsruta när de är många. `Fil > Ångra` (`Ctrl+Z`) lägger tillbaka de
gamla taggarna.

Insticksprogrammet behöver Python-paketet `mutagen`; utan det är kommandona gråa och säger varför.
