# Containere og Android

Pluginnet Containere og Android åbner filerne i en kørende Docker- eller Podman-container eller på en Android-telefon
eller -tablet i et panel: gennemse, vis og rediger dem, og kopiér filer ind og ud med `F5`. Det åbner også et skal
der. Hvert skridt kører en kommando: `docker exec`, `podman exec` eller `adb shell`, så kommandoen skal være
installeret. Et punkt, hvis kommando mangler, er gråt, og dets værktøjstip fortæller, hvad der skal installeres.

## Åbne en container eller en enhed

`Værktøjer > Link > Docker-container...`, *Podman-container...* eller *Android-enhed (adb)...* (også under *Link* i
listen fra `Alt+F1`/`Alt+F2`) åbner en linkhåndtering som de andre protokollers. Under dine gemte links viser den, hvad
der er der lige nu: de kørende containere med deres images eller de tilsluttede enheder med deres modeller. Vælg en og
*Forbind*. `Ctrl+R` læser listen igen, og *Ny* beholder den valgte som et gemt link.

| Linje | Hvad den er |
|---|---|
| *Container* | Containerens navn eller id |
| *Bruger* | Hvem der køres som inde i containeren (`exec -u`). Tom er containerens egen bruger |
| *Serienummer* | Enhedens serienummer, som `adb devices` viser det. En enhed på netværket har også sin port med |
| *Mappe* | Hvor panelet starter. Tom er containerens arbejdsmappe eller `/sdcard` på en enhed |

Fra kommandolinjen: `nav docker://web/srv`, `nav podman://box/` eller `nav adb://R58M123ABC/sdcard/DCIM`.

En enhed skal have USB-fejlfinding slået til og tilladt for denne computer. En enhed, der endnu ikke har tilladt det,
vises som *unauthorized*; tillad det på enheden, og prøv så igen.

## Hvad der virker

Visning, redigering, kopiering ind og ud, oprettelse af mapper, omdøbning, sletning, attributter og links virker alle,
som på en server. En container skal have et skal (`sh`) og de sædvanlige værktøjer (`ls`, `stat`, `cat`), for at dens
filer kan læses; en container, der er bygget uden dem, kan ikke åbnes, hvilket Navigator siger. Stopper en container,
mens den vises, lukkes forbindelsen, og panelet vender tilbage til disken.

## Et skal der

`Værktøjer > Fjernskal > Docker-container...`, *Podman-container...* eller *Android-enhed (adb)...* vælger et sted i
den samme linkhåndtering og åbner et skal der i et vindue: `docker exec -it` med brugerens login-skal eller
`adb shell`, i den valgte mappe. Vinduet lukker, når skallet slutter, og bliver, når selve kommandoen mislykkedes, så
du kan læse hvorfor.
