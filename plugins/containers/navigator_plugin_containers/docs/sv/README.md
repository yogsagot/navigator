# Containrar och Android

Insticksprogrammet Containers and Android öppnar filerna i en körande Docker- eller Podman-container, eller på en
Android-telefon eller -surfplatta, i en panel: bläddra, visa och redigera dem, och kopiera filer in och ut med `F5`.
Det öppnar också ett skal där. Varje steg kör ett kommando: `docker exec`, `podman exec` eller `adb shell`, så
kommandot måste vara installerat. Ett alternativ vars kommando saknas är grått, och dess verktygstips säger vad som
ska installeras.

## Öppna en container eller en enhet

`Verktyg > Länk > Docker-container...`, *Podman-container...* eller *Android-enhet (adb)...* (även under *Länk* i
listan `Alt+F1`/`Alt+F2`) öppnar en länkhanterare som de andra protokollens. Under dina sparade länkar listar den vad
som finns där nu: de körande containrarna med sina avbildningar, eller de anslutna enheterna med sina modeller. Välj
en och tryck på *Anslut*. `Ctrl+R` läser listan igen, och *Ny* behåller den valda som en sparad länk.

| Rad | Vad den är |
|---|---|
| *Container* | Containerns namn eller ID |
| *Användare* | Vem som ska köras som inuti containern (`exec -u`). Tomt är containerns egen användare |
| *Serienummer* | Enhetens serienummer, som `adb devices` listar det. En enhet i nätverket har också sin port |
| *Katalog* | Var panelen börjar. Tomt är containerns arbetskatalog, eller `/sdcard` på en enhet |

Från kommandoraden: `nav docker://web/srv`, `nav podman://box/` eller `nav adb://R58M123ABC/sdcard/DCIM`.

En enhet måste ha USB-felsökning påslagen och tillåten för den här datorn. En enhet som ännu inte har tillåtit det
listas som *unauthorized*; tillåt det på enheten och försök igen.

## Vad som fungerar

Visning, redigering, kopiering in och ut, att skapa kataloger, byta namn, ta bort, attribut och länkar fungerar alla,
som på en server. En container behöver ett skal (`sh`) och de vanliga verktygen (`ls`, `stat`, `cat`) för att dess
filer ska kunna läsas; en container byggd utan dem kan inte öppnas, vilket Navigator säger. En container som stoppas
medan den visas stänger anslutningen, och panelen går tillbaka till disken.

## Ett skal där

`Verktyg > Fjärrskal > Docker-container...`, *Podman-container...* eller *Android-enhet (adb)...* väljer en plats i
samma länkhanterare och öppnar ett skal där i ett fönster: `docker exec -it` med användarens inloggningsskal, eller
`adb shell`, i den valda katalogen. Fönstret stängs när skalet avslutas, och stannar kvar när själva kommandot
misslyckades, så att du kan läsa varför.
