# Sammenligning

## Sammenlign mapper

*Panel > Sammenlign mapper* sammenligner filene i de to panelene etter navn.

![Boksen Sammenlign mapper: hva som skal sammenlignes, og hva som skal gjøres med filene som er ulike](shots/compare-directories.svg)

- *Sammenlign størrelse*, *Sammenlign tid*, *Sammenlign attributter* og *Sammenlign innhold* velger hva som får to
  filer med samme navn til å regnes som like. Bare *Sammenlign innhold* leser filene, og tar lengre tid.
- *Merk* merker i hvert panel filene som ikke har noen motpart i det andre. Når du kopierer de merkede filene over,
  er den andre mappen oppdatert.
- *Fjern merking* fjerner i stedet merkingen fra disse filene.
- *Vindu, rekursivt* sammenligner mappene med alt som ligger i dem, og åpner vinduet Synkroniser.

## Synkroniser

Vinduet Synkroniser lister hver fil som bare finnes på én side eller er ulik, med det venstre panelets mappe til
venstre. Hver rad har en handling: kopier til høyre, kopier til venstre, slett eller hopp over. Vinduet foreslår
én, og menyen *Synkroniser* endrer den for raden under markøren eller for alle rader på én gang.

![Vinduet Synkroniser: tre filer som er ulike, hver med retningen den ville blitt kopiert i, og størrelser og datoer på begge sider](shots/synchronize.svg)

- *Synkroniser*, `F5`, utfører handlingene, etter å ha spurt først.
- *Sammenlign filer*, `Enter` eller `F3`, viser radens to filer side ved side.
- *Sammenlign igjen*, `Ctrl+R`, leser begge mappene på nytt.
- *Vis bare venstre*, *Vis bare høyre*, *Vis ulike* og *Vis like* velger hvilke rader som listes.
- *Trevisning*, `Ctrl+T`, lister radene som et tre av mapper.
- *Alternativer* bestemmer hvordan filene sammenlignes, og en [filmaske](panels.md#filmasker) for hvilke filer som
  tas med.

### Alternativer

*Alternativer* i vinduet Synkroniser bestemmer hva som sammenlignes og hvordan. *OK* sammenligner begge mappene på
nytt.

- *Filmaske* velger filene som tas med; tom sammenligner alt. Mønstrene skilles med `;`. Et `-` foran et mønster
  utelater filene det treffer, og en `/` etter et mønster peker ut mapper: `*.py;-.git/`.
- *Tider er like* sier hvor nær hverandre to tider må være: *Nøyaktig, på sekundet*, *Innen 2 sekunder (FAT)* eller
  *Innen et minutt (FTP)*.
- *Eller nøyaktig en time fra hverandre* regner også tider som ligger én time fra hverandre som like, noe et skifte
  mellom sommer- og vintertid gjør med en FAT-disk.
- *Asymmetrisk: høyre blir en kopi av venstre* foreslår å slette det bare høyre side har, og å kopiere hver fil som er
  ulik til høyre, uansett hvilken som er nyest.

## Sammenlign filer

*Fil > Sammenlign filer* viser to filer side ved side med forskjellene markert. Den tar de to merkede filene i det
aktive panelet. Er ingen merket, tar den filen under markøren og filen med samme navn i det andre panelet, eller,
når det ikke finnes noen med det navnet, filen under det andre panelets markør.

![To versjoner av en fil side ved side, med endrede og tilføyde linjer markert](shots/compare-files.svg)
