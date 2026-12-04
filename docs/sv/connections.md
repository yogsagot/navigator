# Anslutningar

Hur en panel placeras på en server, och hur de anslutningar du använder sparas. Vad varje slags plats är, och de
andra sätten att nå en, beskrivs i [Platser utanför disken](drives.md).

## Länkhanteraren

Varje alternativ i *Verktyg > Länk*, som *SSH (SFTP)* (`Alt+F11`), öppnar de sparade anslutningarna för det
protokollet till vänster och raderna för en anslutning till höger.

![Dialogrutan SSH-länk: tre sparade anslutningar till vänster, och namn, värd, användare, port och katalog för den första till höger](shots/link-manager.svg)

- Dialogrutan öppnas med tomma rader. Fyll i dem och tryck på *Anslut* för en anslutning som inte sparas.
- Välj en anslutning under *Sparade* för att föra in den i raderna. Ett dubbelklick ansluter till den.
- *Ny* skapar en sparad anslutning, under ett namn som du kan skriva över. *Spara* sparar det du ändrat; en ändrad
  anslutning märks med `*`, och att lämna den frågar om den ska sparas. *Ta bort* tar bort anslutningen.
- *Anslut* skickar den aktiva panelen dit. Från *Verktyg > Fjärrskal* öppnar den i stället ett skal i ett fönster.

Raderna är de för [en anslutning](#en-anslutning). Var och en minns vad den innehöll tidigare; `Down` på en rad
öppnar dess historik.

SSH-hanteraren har tre till:

- *ssh-alternativ* skickas till `ssh` när ett fjärrskal öppnas.
- *Portar* ställer in anslutningens [portvidarebefordringar](#portvidarebefordringar).
- *Kopiera nyckel* lägger en av dina publika nycklar på servern, så att senare anslutningar inte behöver något
  lösenord.

rclone-hanterarens *Konfigurera* kör `rclone config` för att ställa in fjärrplatser.

## En anslutning

![Dialogrutan SSH-länk ifylld: värd, användare, port, katalog och namn, samt Behåll i länklistan](shots/connect.svg)

| Rad | Vad den är |
|---|---|
| *Host* | Serverns namn eller adress. För SSH fungerar ett `Host`-namn från `~/.ssh/config`, och det som filen säger fyller i en användare och en port som lämnats tomma |
| *Användare* | Användaren att ansluta som |
| *Port* | Porten, när den inte är protokollets vanliga |
| *Katalog* | Där panelen börjar på servern |
| *Namn* | Namnet som anslutningen sparas under |

Raderna skiljer sig något mellan protokollen: en FTP-anslutning har *Kryptera med TLS*, som gör den till FTPS, och
en GVfs/KIO-plats har bara ett *Namn* och en *URI*.

*Behåll i länklistan* sparar anslutningen under dess namn, för att ansluta igen i ett steg.

## Lösenord och lösenfraser

En servers lösenord, eller lösenfrasen för en privat nyckel, efterfrågas när anslutningen behöver det. *Spara i
nyckelring* sparar det i skrivbordets nyckelring, så att det inte efterfrågas igen. Det visas bara där det finns en
nyckelring att spara det i.

## En okänd värdnyckel

Första gången du ansluter till en SSH-server finns dess värdnyckel inte i `~/.ssh/known_hosts`, och du får frågan om
du vill fortsätta, så som `ssh` frågar.

![Frågan Okänd SSH-värd: värden, dess nyckeltyp och fingeravtryck, och knapparna Godta, Spara och Avbryt](shots/host-key.svg)

- *Godta* litar på nyckeln bara för den här anslutningen.
- *Spara* skriver även in den i `~/.ssh/known_hosts`, så att du inte tillfrågas igen.
- *Avbryt* ansluter inte.

Jämför det visade fingeravtrycket med ett som du fått från serverns administratör innan du godtar.

## Portvidarebefordringar

*Portar* i SSH-hanteraren listar en anslutnings portvidarebefordringar. *Lägg till*, *Redigera* och *Ta bort* ändrar
listan, som sparas med anslutningen när du sparar den.

![Dialogrutan Portvidarebefordringar: två lokala vidarebefordringar, en fjärr och en dynamisk SOCKS, med Lägg till, Redigera och Ta bort](shots/port-forwards.svg)

| Typ | Vad den gör |
|---|---|
| *Lokal (-L)* | En port på den här datorn leder till målet, som nås från servern |
| *Fjärr (-R)* | En port på servern leder till målet, som nås från den här datorn |
| *Dynamisk, SOCKS (-D)* | En port på den här datorn är en SOCKS-proxy genom servern |

*Lyssningsadress* och *Lyssningsport* är den ände som väntar på anslutningar, och *Målvärd* och *Målport* dit de
skickas. En dynamisk vidarebefordran har inget mål.

## Sparade länkar

*Verktyg > Sparade länkar* listar de sparade anslutningarna för alla protokoll i en dialogruta. *Anslut* öppnar
den under markören, *Redigera* ändrar den, *Lägg till* skapar en ny och *Ta bort* tar bort den. Ändringarna sparas
när du lämnar med *OK*.

![Dialogrutan Sparade länkar: fem anslutningar över SFTP, FTP, SMB och S3, var och en med namn, protokoll och server](shots/saved-links.svg)

*Verktyg > Koppla från*, `Alt+H`, stänger en anslutning; en panel som visade den går tillbaka till disken.
