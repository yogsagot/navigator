# Webdeling

Pluginet Webdeling sender filer til en telefon, en tablet eller en anden computer på samme netværk, uden kabler, sky
eller apps: Navigator tilbyder filerne på en midlertidig webside, og den anden enhed åbner den ved at scanne en QR-kode.

## Deling

Markér filer (og mapper), og vælg `Værktøjer > Plugins > Webdeling...` eller *Del på netværket...* i
højrekliksmenuen (under *Plugins*). Et vindue åbnes med:

- en QR-kode: scan den med telefonens kamera for at åbne siden;
- adressen, som kan tastes ind i en anden computers browser (*Kopiér adresse* lægger den i udklipsholderen);
- hvor mange gange noget er blevet hentet, i titlen og ved siden af adressen.

Siden viser, hvad der deles: hver fil til download, hver mappe som en zip med dens indhold og, når der er mere end én,
det hele som én zip. Luk vinduet, eller tryk på *Stop deling*, for at afslutte delingen; den slutter også, når Navigator
afsluttes. Du kan arbejde videre i Navigator, mens den deler.

## Hvad der er godt at vide om sikkerheden

- Adressen indeholder en tilfældig kode. En enhed uden den – eller med en forkert – får *not found*, og intet andet
  bliver nogensinde tilbudt: kun det, du har markeret, aldrig andre af computerens filer. Et link i en delt mappe, der
  fører ud af den, udelades af dens zip.
- Delingen gælder kun på det lokale netværk og varer kun, mens dens vindue er åbent.
- Siden er almindelig HTTP, ikke HTTPS: alle på samme netværk, der ser adressen, kan hente filerne. Brug den på et
  netværk, du stoler på (hjemme, ikke på en cafés Wi-Fi).
- En firewall på denne computer kan holde andre enheder ude: tillad porten, der står i adressen, eller angiv en fast
  port (se nedenfor), og tillad den.

## Modtagelse af filer

Når `allow_upload` er slået til, har siden også *Send files here* (send filer hertil): filer sendt fra telefonen havner
i panelets mappe under deres egne navne (nummereret, hvis navnet er optaget), hver højst så stor som grænsen. Slået fra
fra start.

## Indstillinger

I `navigator.ini`, under `[plugin_share]`:

| Indstilling | Hvad den gør |
|---|---|
| `allow_upload` | Siden tager imod filer, der sendes til den (slået fra fra start) |
| `max_upload_mib` | Den største fil, der kan sendes, i MiB (2048) |
| `address` | Adressen, der deles på; tom: denne computers adresse på det lokale netværk |
| `port` | Porten; 0 (fra start): en hvilken som helst ledig |

QR-koden kræver Python-pakken `segno`; uden den viser vinduet kun adressen.
