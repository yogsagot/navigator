# Forbindelser

Hvordan et panel sættes på en server, og hvordan de forbindelser, du bruger, gemmes. Hvad hver slags sted er, og de
andre måder at nå et på, står i [Andre steder end disken](drives.md).

## Linkhåndteringen

Hvert punkt under *Værktøjer > Link*, såsom *SSH (SFTP)* (`Alt+F11`), åbner de forbindelser, der er gemt for den
protokol, til venstre og linjerne for én forbindelse til højre.

![Boksen SSH-link: tre gemte forbindelser til venstre, navn, host, bruger, port og mappe for den første til højre](shots/link-manager.svg)

- Boksen åbner med tomme linjer. Udfyld dem og tryk på *Forbind* for en forbindelse, der ikke gemmes.
- Vælg en forbindelse under *Gemte* for at lægge den i linjerne. Et dobbeltklik forbinder til den.
- *Ny* opretter en gemt forbindelse under et navn, du kan skrive over. *Gem* beholder dine ændringer; en ændret
  forbindelse er markeret med `*`, og når du forlader den, spørges der, om den skal gemmes. *Slet* fjerner
  forbindelsen.
- *Forbind* sender det aktive panel dertil. Fra *Værktøjer > Fjernskal* åbner den i stedet et skal i et vindue.

Linjerne er dem fra [en forbindelse](#en-forbindelse). Hver husker, hvad den indeholdt før; `Down` på en linje åbner
dens historik.

SSH-håndteringen har tre mere:

- *ssh-valg* sendes til `ssh`, når et fjernskal åbnes.
- *Videresendelser* angiver forbindelsens [portvideresendelser](#portvideresendelser).
- *Kopiér nøgle* lægger en af dine offentlige nøgler på serveren, så senere forbindelser ikke behøver nogen
  adgangskode.

rclone-håndteringens *Konfigurér* kører `rclone config` for at sætte fjernlagre op.

## En forbindelse

![Boksen SSH-link udfyldt: host, bruger, port, mappe og navn samt Gem i linklisten](shots/connect.svg)

| Linje | Hvad den er |
|---|---|
| *Host* | Serverens navn eller adresse. For SSH virker et `Host`-navn fra `~/.ssh/config`, og det, filen siger, udfylder en bruger og en port, der er ladet tom |
| *Bruger* | Den bruger, der forbindes som |
| *Port* | Porten, når den ikke er protokollens sædvanlige |
| *Mappe* | Hvor panelet starter på serveren |
| *Navn* | Det navn, forbindelsen gemmes under |

Linjerne er lidt forskellige fra protokol til protokol: en FTP-forbindelse har *Kryptér med TLS*, som gør den til
FTPS, og et GVfs/KIO-sted har kun et *Navn* og en *URI*.

*Gem i linklisten* gemmer forbindelsen under dens navn, så du kan forbinde igen i ét trin.

## Adgangskoder og adgangsfraser

En servers adgangskode, eller adgangsfrasen til en privat nøgle, bliver spurgt om, når forbindelsen har brug for en.
*Gem i nøglering* husker den i skrivebordets nøglering, så der ikke spørges igen. Den vises kun, hvor der er en
nøglering at gemme den i.

## En ukendt værtsnøgle

Første gang du forbinder til en SSH-server, står dens værtsnøgle ikke i `~/.ssh/known_hosts`, og du bliver spurgt,
om du vil fortsætte, ligesom `ssh` spørger.

![Spørgsmålet Ukendt SSH-host: hosten, nøglens type og fingeraftryk samt knapperne Accepter, Gem og Annuller](shots/host-key.svg)

- *Accepter* stoler på nøglen kun for denne forbindelse.
- *Gem* skriver den også til `~/.ssh/known_hosts`, så der ikke spørges igen.
- *Annuller* forbinder ikke.

Sammenlign det viste fingeraftryk med et, du har fået af serverens administrator, før du accepterer.

## Portvideresendelser

*Videresendelser* i SSH-håndteringen viser en forbindelses portvideresendelser. *Tilføj*, *Redigér* og *Slet*
ændrer listen, som gemmes sammen med forbindelsen, når du gemmer den.

![Boksen Portvideresendelser: to lokale videresendelser, en fjern og en dynamisk SOCKS med Tilføj, Redigér og Slet](shots/port-forwards.svg)

| Slags | Hvad den gør |
|---|---|
| *Lokal (-L)* | En port på denne maskine fører til målet, set fra serveren |
| *Fjern (-R)* | En port på serveren fører til målet, set fra denne maskine |
| *Dynamisk, SOCKS (-D)* | En port på denne maskine er en SOCKS-proxy gennem serveren |

*Lytteadresse* og *Lytteport* er den ende, der venter på forbindelser, og *Målvært* og *Målport* er det sted, de
sendes hen. En dynamisk videresendelse har intet mål.

## Gemte links

*Værktøjer > Gemte links* viser de gemte forbindelser for alle protokoller i én boks. *Forbind* åbner den under
markøren, *Redigér* ændrer den, *Tilføj* opretter en ny og *Slet* fjerner den. Ændringerne beholdes, når du
forlader boksen med *OK*.

![Boksen Gemte links: fem forbindelser over SFTP, FTP, SMB og S3, hver med sit navn, sin protokol og sin server](shots/saved-links.svg)

*Værktøjer > Afbryd forbindelse*, `Alt+H`, lukker en forbindelse; et panel, der viste den, vender tilbage til disken.
