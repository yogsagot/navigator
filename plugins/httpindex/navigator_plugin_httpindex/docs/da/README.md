# HTTP-mapper

Pluginnet HTTP-mapper åbner en webservers mappeliste i et panel: de sider, som Apache, nginx, lighttpd, Caddy eller
`python -m http.server` laver af en mappe, såsom en distributions spejl, en byggeservers downloads eller en kollegas
delte mappe. Deres filer vises, som en mappes filer gør. `F3` viser en, `F5` kopierer filer ud til det andet panel, og
`Enter` går ind i en mappe.

## Åbne en

- `Værktøjer > Link > HTTP-mappe...` eller *HTTP-mappe...* under *Link* i listen fra `Alt+F1`/`Alt+F2`: skriv
  adressen, såsom `https://mirror.example.org/pub/`.
- På kommandolinjen ved start: `nav https://mirror.example.org/pub/`.

`Alt+H` (Afbryd forbindelse) lukker den, ligesom ethvert link.

## Hvad der vises

Navnene kommer fra sidens links: hvert link til noget i den mappe er en post, og et, der ender på `/`, er en mappe.
Links andre steder hen, sidens sorteringslinks og dens overordnede mappe udelades. Tid og størrelse er det, siden viser.
Mange servere afrunder størrelsen (`12K`), så panelets størrelser kan være omtrentlige; den størrelse, der bruges ved
visning eller kopiering, er serverens nøjagtige.

`F3` læser en stor fil et stykke ad gangen, når serveren tillader det, så en stor fil åbner med det samme. Ellers
hentes filen først i sin helhed. Intet kan skrives: kopiering ind i panelet, sletning, omdøbning og oprettelse af
mapper er nedtonet.

## Adgangskoder

En server, der beder om en adgangskode, kræver et brugernavn i adressen: `https://ann@files.example.org/private/`.
Navigator spørger så om adgangskoden, og *Gem i nøglering* gemmer den i skrivebordets nøglering. Den sendes kun til
den server og videregives ikke til det sted, serveren omdirigerer til.

Foretræk `https://`-adresser til alt, der kræver en adgangskode: over `http://` sendes adgangskoden ukrypteret.
