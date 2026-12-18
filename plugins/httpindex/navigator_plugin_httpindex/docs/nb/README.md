# HTTP-mapper

Utvidelsen HTTP-mapper åpner en nettjeners mappeoversikt i et panel: sidene Apache, nginx, lighttpd, Caddy eller `python -m http.server` lager av en mappe, for eksempel et distribusjonsspeil, nedlastingene på en byggetjener eller en kollegas delte mappe. Filene deres listes slik en mappes filer gjør. `F3` viser en, `F5` kopierer filer ut til det andre panelet, og `Enter` går inn i en mappe.

## Åpne en

- `Verktøy > Kobling > HTTP-mappe...`, eller *HTTP-mappe...* under *Kobling* i `Alt+F1`/`Alt+F2`-listen: skriv inn adressen, for eksempel `https://mirror.example.org/pub/`.
- På kommandolinjen ved oppstart: `nav https://mirror.example.org/pub/`.

`Alt+H` (Koble fra) lukker den, slik det gjør med enhver kobling.

## Hva som vises

Navnene kommer fra sidens lenker: hver lenke til noe i den mappen er en oppføring, og en som slutter på `/`, er en mappe. Lenker andre steder, sidens sorteringslenker og overordnet mappe utelates. Tid og størrelse er det siden viser. Mange tjenere runder av størrelsen (`12K`), så panelets størrelser kan være omtrentlige; størrelsen som brukes ved visning eller kopiering, er tjenerens nøyaktige.

`F3` leser en stor fil bit for bit når tjeneren tillater det, så en stor fil åpnes med en gang. Ellers hentes filen hel først. Ingenting kan skrives: kopiering inn i panelet, sletting, endring av navn og oppretting av mapper er nedtonet.

## Passord

En tjener som ber om passord, trenger et brukernavn i adressen: `https://ann@files.example.org/private/`. Navigator spør da etter passordet, og *Lagre i nøkkelring* tar vare på det i skrivebordets nøkkelring. Det sendes bare til den tjeneren, og sendes ikke videre dit tjeneren omdirigerer.

Foretrekk `https://`-adresser for alt som trenger passord: over `http://` går passordet ukryptert.
