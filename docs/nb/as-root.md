# Arbeid som root

Når et trinn på disken din blir avvist fordi du mangler tillatelse, kan Navigator utføre det på nytt som root. Den
ber om passordet ditt gjennom `sudo`, eller lar `pkexec` spørre. Passordet blir ikke lagret, men root-tilgangen
forblir åpen noen minutter etter det siste trinnet, og lukkes når Navigator avsluttes.

## Spørsmålet Som root

Når kopiering, flytting, sletting, omdøping, oppretting av en mappe eller lenke, endring av attributter, lagring i
redigereren eller lesing av en fil blir avvist, tilbyr meldingen *Som root*: ved siden av *Hopp over* og *Avbryt*
når det er flere filer å fortsette med, som ved kopiering eller sletting, og bare ved siden av *Avbryt* ellers. Velg
det, oppgi passordet ditt, og trinnet utføres på nytt som root -- det samme gjelder alle senere trinn i samme
handling, uten at du blir spurt igjen.

Å gå inn i en mappe du ikke har lov til å lese, gir det samme spørsmålet. Når du svarer ja, viser panelet mappen
som root: stien vises som `root:///path`, og kopiering, sletting, visning, redigering og resten fungerer der som
andre steder. Kommandoer som ville kjørt som deg i stedet for som root, for eksempel *I panel* og *Vis harde
lenker*, er nedtonet der. Når du går opp til en mappe du har lov til å lese, går panelet tilbake til disken.

## Root-tilgang

*Verktøy > Hev til root-tilgang* ber om passordet én gang og holder root-tilgangen åpen: så lenge den er åpen, åpnes
en mappe du ikke har lov til å lese som root uten å spørre, og [konsollen](console.md) kjører et root-skall som
følger panelet. Mens den er åpen, vises *ROOT* på menylinjen ved siden av klokken, og på tastelinjen når
menylinjen er skjult eller konsollen vises.

*Verktøy > Lukk root-tilgang* -- samme menyvalg, omdøpt mens root-tilgangen er åpen -- eller et klikk på *ROOT*
lukker den: panelene som bladde som root, går tilbake til disken, og konsollen går tilbake til ditt eget skall.

Root-tilgangen lukkes også av seg selv når den ikke har vært brukt på en stund, og alltid når Navigator avsluttes.

## Innstillinger

På siden [System](settings.md#system) i innstillingene:

- *Root-tilgang* velger hvordan du blir root: *Auto* bruker `sudo`, ellers `pkexec`; *sudo* og *pkexec* bruker bare
  det ene; *Tilby aldri* slår det av. Med *Tilby aldri*, eller når ingen av programmene er installert, er det ingenting
  som tilbyr *Som root*.
- *Hold root åpen* er hvor mange minutter root-tilgangen forblir åpen etter det siste trinnet. Med `0` lukkes den
  så snart hver handling er ferdig.

Kjører du allerede Navigator som root, tilbys ingenting: hvert trinn er root sitt.
