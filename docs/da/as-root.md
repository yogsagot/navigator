# Arbejde som root

Når et trin på din disk bliver afvist, fordi du mangler tilladelsen, kan Navigator udføre det igen som root. Den
beder om din adgangskode gennem `sudo`, eller lader `pkexec` spørge. Adgangskoden gemmes ikke, men root-adgangen
forbliver åben nogle minutter efter sit sidste trin og lukker, når Navigator afsluttes.

## Spørgsmålet Som root

Når kopiering, flytning, sletning, omdøbning, oprettelse af en mappe eller et link, ændring af attributter, gemning
i editoren eller læsning af en fil bliver afvist, tilbyder meddelelsen *Som root*: ved siden af *Spring over* og
*Annuller*, når der er flere filer at fortsætte med, som ved kopiering eller sletning, og kun ved siden af
*Annuller* ellers. Vælg den, giv din adgangskode, og trinnet udføres igen som root -- og det samme gælder hvert
senere trin i samme handling, uden at der spørges igen.

Hvis du går ind i en mappe, du ikke må læse, stilles det samme spørgsmål. Når det er besvaret, viser panelet mappen
som root: dens sti vises som `root:///path`, og kopiering, sletning, visning, redigering og resten virker der som
alle andre steder. Kommandoer, der ville køre som dig i stedet for som root, såsom *I panel* og *Vis harde links*,
er nedtonede der. Hvis du går op i en mappe, du må læse, vender panelet tilbage til disken.

## Root-adgang

*Værktøjer > Hæv til root-adgang* spørger om adgangskoden én gang og holder root-adgangen åben: indtil den lukkes,
åbnes en mappe, du ikke må læse, som root uden at spørge, og [konsollen](console.md) kører et root-skal, der følger
panelet. Mens den er åben, vises *ROOT* på menulinjen ved siden af uret og på tastelinjen, når menulinjen er skjult,
eller konsollen vises.

*Værktøjer > Luk root-adgang* -- det samme menupunkt, omdøbt mens root-adgangen er åben -- eller et klik på *ROOT*
lukker den: de paneler, der browsede som root, vender tilbage til disken, og konsollen vender tilbage til dit eget
skal.

Root-adgangen lukker også af sig selv, når den ikke har været brugt i et stykke tid, og altid når Navigator
afsluttes.

## Indstillinger

På siden [System](settings.md#system) i indstillingerne:

- *Root-adgang* vælger, hvordan man bliver root: *Auto* bruger `sudo`, ellers `pkexec`; *sudo* og *pkexec* bruger
  netop det program; *Tilbyd aldrig* slår det fra. Med *Tilbyd aldrig*, eller når ingen af programmerne er
  installeret, tilbyder intet *Som root*.
- *Hold root åben* er det antal minutter, root-adgangen forbliver åben efter sit sidste trin. Med `0` lukker den,
  så snart hver handling er slut.

Hvis Navigator allerede kører som root, tilbydes intet: hvert trin er root's.
