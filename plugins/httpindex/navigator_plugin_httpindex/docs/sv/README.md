# HTTP-kataloger

Insticksprogrammet HTTP-kataloger öppnar en webbservers kataloglistning i en panel: sidorna som Apache, nginx,
lighttpd, Caddy eller `python -m http.server` gör av en katalog, till exempel en distributions spegel, en byggservers
nedladdningar eller en kollegas delade mapp. Deras filer listas som en katalogs. `F3` visar en, `F5` kopierar filer
ut till den andra panelen och `Enter` går in i en katalog.

## Öppna en

- `Verktyg > Länk > HTTP-katalog...`, eller *HTTP-katalog...* under *Länk* i listan `Alt+F1`/`Alt+F2`: skriv
  adressen, till exempel `https://mirror.example.org/pub/`.
- På kommandoraden vid start: `nav https://mirror.example.org/pub/`.

`Alt+H` (Koppla från) stänger den, som den gör med varje länk.

## Vad som visas

Namnen kommer från sidans hyperlänkar: varje hyperlänk till något i den katalogen är en post, och en som slutar på
`/` är en katalog. Hyperlänkar till annat håll, sidans sorteringslänkar och dess överordnade katalog utelämnas. Tid
och storlek är det sidan visar. Många servrar avrundar storleken (`12K`), så panelens storlekar kan vara
ungefärliga; storleken som används vid visning eller kopiering är serverns exakta.

`F3` läser en stor fil en bit i taget när servern tillåter det, så en stor fil öppnas direkt. Annars hämtas filen
hel först. Inget kan skrivas: att kopiera in i panelen, ta bort, byta namn och skapa kataloger är nedtonat.

## Lösenord

En server som frågar efter ett lösenord behöver ett användarnamn i adressen: `https://ann@files.example.org/private/`.
Navigator frågar då efter lösenordet, och *Spara i nyckelring* sparar det i skrivbordets nyckelring. Det skickas bara
till den servern och lämnas inte vidare dit servern omdirigerar.

Föredra adresser med `https://` för allt som behöver ett lösenord: över `http://` går lösenordet okrypterat.
