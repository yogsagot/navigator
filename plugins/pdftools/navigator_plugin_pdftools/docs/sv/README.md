# PDF-bearbetning

Verktygen i PDF-bearbetning arbetar på PDF-filerna som är valda i panelen: de markerade, eller den under markören. De
finns under
`Verktyg > Insticksprogram > PDF-bearbetning`; *Rotera sidor* och *Extrahera sidor* finns också i en PDF:s
högerklicksmeny (under *Insticksprogram*).

Varje ny fil hamnar bredvid originalet, i samma katalog, och en befintlig fil skrivs aldrig över: ett namn som är
upptaget får ett nummer, som i `merged (2).pdf`. Det enda undantaget är *Rotera sidor* med *Ersätt originalet*.
En fil skrivs hel eller inte alls, och en lång åtgärd visar hur den fortskrider och kan avbrytas.

## Slå ihop

`Slå ihop...` lägger sidorna i de valda PDF-filerna (två eller fler) efter varandra i en ny fil. Rutan listar dem i
den ordning som deras sidor kommer att följa: flytta en med *Flytta upp* och *Flytta ned*, och ge den nya filen ett
namn (`merged.pdf` från början).

## Dela upp i sidor

Varje sida i varje vald PDF blir en egen fil: `report.pdf` ger `report-001.pdf`, `report-002.pdf` och så vidare.

## Extrahera sidor

Frågar vilka sidor och skriver dem sedan, i den angivna ordningen, till en ny fil som namnges efter dem:
`report-p1-3,5.pdf`. Sidor anges som i en utskriftsdialog: `1-3, 5, 8-` är sidorna 1 till 3, sidan 5 och sidorna från
8 till slutet; `3,1` lägger sidan 3 före sidan 1.

## Rotera sidor

Frågar vilka sidor (alla från början) och åt vilket håll: 90 grader medurs, 180 grader eller 90 grader moturs.
Resultatet hamnar i `report-rotated.pdf`, eller, med *Ersätt originalet*, över själva filen.

## Kryptera och dekryptera

`Kryptera...` frågar efter ett lösenord två gånger och skriver `report-encrypted.pdf`, som frågar efter det lösenordet
när den öppnas. Den använder AES-256 när Python-paketet `cryptography` är installerat; utan det används det svagare
RC4, och du får veta det.

`Dekryptera...` frågar efter lösenordet för de valda krypterade PDF-filerna och skriver `report-decrypted.pdf` utan
lösenord.

En PDF som kräver ett lösenord kan inte slås ihop, delas upp, få sidor extraherade eller roteras: dekryptera den
först.
