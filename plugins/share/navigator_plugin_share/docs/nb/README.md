# Nettdeling

Utvidelsen share sender filer til en telefon, et nettbrett eller en annen datamaskin på samme nettverk, uten kabler,
sky eller apper: Navigator tilbyr filene på en midlertidig nettside, og den andre enheten åpner den ved å skanne en
QR-kode.

## Deling

Merk filer (og mapper) og velg `Verktøy > Utvidelser > Nettdeling...`, eller *Del på nettverket...* i
høyreklikkmenyen (under *Utvidelser*). Et vindu åpnes med:

- en QR-kode: skann den med telefonens kamera for å åpne siden;
- adressen, til å skrive inn i en annen datamaskins nettleser (*Kopier adresse* legger den på utklippstavlen);
- hvor mange ganger noe er lastet ned, i tittelen og ved siden av adressen.

Siden viser det som deles: hver fil til nedlasting, hver mappe som en zip av innholdet, og, når det er flere, alt
samlet i én zip. Lukk vinduet, eller trykk *Stopp deling*, for å avslutte delingen; den slutter også når Navigator
avsluttes. Du kan fortsette å arbeide i Navigator mens den deler.

## Det som er greit å vite om sikkerhet

- Adressen inneholder en tilfeldig kode. En enhet uten den – eller med feil kode – får *not found* (ikke funnet), og
  ingenting annet blir noen gang tilbudt: bare det du merket, aldri andre filer på datamaskinen. En lenke i en delt
  mappe som fører ut av den, utelates fra mappens zip.
- Delingen er bare på det lokale nettverket, og varer bare mens vinduet er åpent.
- Siden er vanlig HTTP, ikke HTTPS: alle på samme nettverk som ser adressen, kan hente filene. Bruk den på et
  nettverk du stoler på (hjemme, ikke på en kafés Wi-Fi).
- En brannmur på denne datamaskinen kan stenge ute andre enheter: tillat porten som vises i adressen, eller sett en
  fast port (nedenfor) og tillat den.

## Motta filer

Med `allow_upload` på har siden også *Send files here* (Send filer hit): filer sendt fra telefonen havner i panelets
mappe, under sine egne navn (nummerert hvis navnet er tatt), hver ikke større enn grensen. Av i begynnelsen.

## Innstillinger

I `navigator.ini`, under `[plugin_share]`:

| Innstilling | Hva den gjør |
|---|---|
| `allow_upload` | Siden tar imot filer som sendes til den (av i begynnelsen) |
| `max_upload_mib` | Den største filen som kan sendes, i MiB (2048) |
| `address` | Adressen det deles på; tom: denne datamaskinens adresse på det lokale nettverket |
| `port` | Porten; 0 (i begynnelsen): en hvilken som helst ledig |

QR-koden trenger Python-pakken `segno`; uten den viser vinduet bare adressen.
