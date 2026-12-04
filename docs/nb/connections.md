# Tilkoblinger

Hvordan et panel kobles til en tjener, og hvordan tilkoblingene du bruker, blir lagret. Hva hvert slags sted er, og
de andre måtene å nå dem på, står i [Andre steder enn disken](drives.md).

## Koblingsbehandleren

Hvert menyvalg under *Verktøy > Kobling*, for eksempel *SSH (SFTP)* (`Alt+F11`), åpner tilkoblingene som er lagret
for den protokollen til venstre og linjene for én tilkobling til høyre.

![Boksen SSH-kobling: tre lagrede tilkoblinger til venstre, navn, vert, bruker, port og mappe for den første til høyre](shots/link-manager.svg)

- Boksen åpnes med tomme linjer. Fyll dem ut og trykk *Koble til* for en tilkobling som ikke lagres.
- Velg en tilkobling under *Lagrede* for å sette den inn i linjene. Dobbeltklikk kobler til den.
- *Ny* lager en lagret tilkobling, under et navn du kan skrive over. *Lagre* beholder det du endret; en endret
  tilkobling er merket med `*`, og når du forlater den, blir du spurt om du vil lagre. *Slett* fjerner tilkoblingen.
- *Koble til* sender det aktive panelet dit. Fra *Verktøy > Eksternt skall* åpner det i stedet et skall i et vindu.

Linjene er de samme som i [en tilkobling](#en-tilkobling). Hver husker hva den inneholdt sist; `Down` på en linje
åpner historikken for den.

SSH-behandleren har tre til:

- *ssh-valg* sendes til `ssh` når et eksternt skall åpnes.
- *Videresendinger* setter opp tilkoblingens [portvideresendinger](#portvideresendinger).
- *Kopier nøkkel* legger en av de offentlige nøklene dine på tjeneren, slik at senere tilkoblinger ikke trenger
  passord.

rclone-behandlerens *Konfigurer* kjører `rclone config` for å sette opp eksterne lagre.

## En tilkobling

![Boksen SSH-kobling utfylt: vert, bruker, port, mappe og navn, og Behold i koblingslisten](shots/connect.svg)

| Linje | Hva den er |
|---|---|
| *Host* | Tjenerens navn eller adresse. For SSH fungerer et `Host`-navn fra `~/.ssh/config`, og det filen sier, fyller ut en bruker og en port som er latt tomme |
| *Bruker* | Brukeren det skal kobles til som |
| *Port* | Porten, når den ikke er protokollens vanlige |
| *Mappe* | Der panelet starter på tjeneren |
| *Navn* | Navnet tilkoblingen lagres under |

Linjene er litt forskjellige fra protokoll til protokoll: en FTP-tilkobling har *Krypter med TLS*, som gjør den til
FTPS, og et GVfs/KIO-sted har bare et *Navn* og en *URI*.

*Behold i koblingslisten* lagrer tilkoblingen under navnet, så du kan koble til igjen i ett trinn.

## Passord og passfraser

En tjeners passord, eller passfrasen til en privat nøkkel, spørres det om når tilkoblingen trenger det. *Lagre i
nøkkelring* husker det i skrivebordets nøkkelring, så det ikke spørres om igjen. Det vises bare der det finnes en
nøkkelring å lagre det i.

## En ukjent vertsnøkkel

Første gang du kobler til en SSH-tjener, er vertsnøkkelen ikke i `~/.ssh/known_hosts`, og du blir spurt om du vil
fortsette, slik `ssh` spør.

![Spørsmålet Ukjent SSH-vert: verten, nøkkeltypen og fingeravtrykket, og knappene Godta, Lagre og Avbryt](shots/host-key.svg)

- *Godta* stoler på nøkkelen bare for denne tilkoblingen.
- *Lagre* skriver den også til `~/.ssh/known_hosts`, så du slipper å bli spurt igjen.
- *Avbryt* kobler ikke til.

Sammenlign fingeravtrykket som vises med et du har fått fra tjenerens administrator, før du godtar.

## Portvideresendinger

*Videresendinger* i SSH-behandleren lister en tilkoblings portvideresendinger. *Legg til*, *Rediger* og *Slett*
endrer listen, som lagres sammen med tilkoblingen når du lagrer den.

![Boksen Portvideresendinger: to lokale videresendinger, en ekstern og en dynamisk SOCKS, med Legg til, Rediger og Slett](shots/port-forwards.svg)

| Slag | Hva den gjør |
|---|---|
| *Lokal (-L)* | En port på denne maskinen fører til målet, nådd fra tjeneren |
| *Ekstern (-R)* | En port på tjeneren fører til målet, nådd fra denne maskinen |
| *Dynamisk, SOCKS (-D)* | En port på denne maskinen er en SOCKS-mellomtjener gjennom tjeneren |

*Lytteadresse* og *Lytteport* er enden som venter på tilkoblinger, og *Målvert* og *Målport* der de sendes videre.
En dynamisk videresending har intet mål.

## Lagrede koblinger

*Verktøy > Lagrede koblinger* lister de lagrede tilkoblingene for alle protokoller i én boks. *Koble til* åpner den
under markøren, *Rediger* endrer den, *Legg til* lager en ny og *Slett* fjerner den. Endringene beholdes når du
forlater boksen med *OK*.

![Boksen Lagrede koblinger: fem tilkoblinger over SFTP, FTP, SMB og S3, hver med navn, protokoll og tjener](shots/saved-links.svg)

*Verktøy > Koble fra*, `Alt+H`, lukker en tilkobling; et panel som viste den, går tilbake til disken.
