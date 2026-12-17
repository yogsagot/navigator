# Containere og Android

Utvidelsen Containere og Android åpner filene i en kjørende Docker- eller Podman-container, eller på en Android-telefon eller et Android-nettbrett, i et panel: bla gjennom, vis og rediger dem, og kopier filer inn og ut med `F5`. Den åpner også et skall der. Hvert steg kjører en kommando: `docker exec`, `podman exec` eller `adb shell`, så kommandoen må være installert. Et punkt der kommandoen mangler, er grått, og verktøytipset sier hva som må installeres.

## Åpne en container eller en enhet

`Verktøy > Kobling > Docker-container...`, *Podman-container...* eller *Android-enhet (adb)...* (også under *Kobling* i `Alt+F1`/`Alt+F2`-listen) åpner en koblingsbehandler som for de andre protokollene. Under de lagrede koblingene dine viser den det som er der nå: de kjørende containerne med avbildningene sine, eller de tilkoblede enhetene med modellene sine. Velg en og *Koble til*. `Ctrl+R` leser listen på nytt, og *Ny* tar vare på den valgte som en lagret kobling.

| Linje | Hva den er |
|---|---|
| *Container* | Containerens navn eller ID |
| *Bruker* | Hvem det skal kjøres som inne i containeren (`exec -u`). Tom betyr containerens egen bruker |
| *Serienummer* | Enhetens serienummer, slik `adb devices` viser det. En enhet på nettverket har også porten sin |
| *Mappe* | Hvor panelet starter. Tom betyr containerens arbeidsmappe, eller `/sdcard` på en enhet |

Fra kommandolinjen: `nav docker://web/srv`, `nav podman://box/` eller `nav adb://R58M123ABC/sdcard/DCIM`.

En enhet må ha USB-feilsøking slått på og tillatt for denne datamaskinen. En enhet som ikke har tillatt det ennå, vises som *unauthorized*; tillat det på enheten og prøv igjen.

## Hva som virker

Visning, redigering, kopiering inn og ut, oppretting av mapper, endring av navn, sletting, attributter og lenker virker, som på en server. En container trenger et skall (`sh`) og de vanlige verktøyene (`ls`, `stat`, `cat`) for at filene skal kunne leses; en container bygd uten dem kan ikke åpnes, og det sier Navigator. En container som stopper mens den vises, lukker tilkoblingen, og panelet går tilbake til disken.

## Et skall der

`Verktøy > Eksternt skall > Docker-container...`, *Podman-container...* eller *Android-enhet (adb)...* velger et sted i den samme koblingsbehandleren og åpner et skall der i et vindu: `docker exec -it` med brukerens innloggingsskall, eller `adb shell`, i den valgte mappen. Vinduet lukkes når skallet avsluttes, og blir stående når selve kommandoen mislyktes, slik at du kan lese hvorfor.
