# Sammenligning

## Sammenlign mapper

*Panel > Sammenlign mapper* sammenligner de to panelers filer efter navn.

![Boksen Sammenlign mapper: hvad der skal sammenlignes, og hvad der skal ske med de filer, der er forskellige](shots/compare-directories.svg)

- *Sammenlign størrelse*, *Sammenlign tid*, *Sammenlign attributter* og *Sammenlign indhold* vælger, hvad der får to
  filer med samme navn til at tælle som ens. Kun *Sammenlign indhold* læser filerne og tager længere tid.
- *Markér* markerer i hvert panel de filer, der ikke har nogen pendant i det andet. Hvis du kopierer de markerede
  filer over, bringes den anden mappe ajour.
- *Afmarkér* fjerner i stedet markeringen fra disse filer.
- *Vindue, rekursivt* sammenligner mapperne med alt, hvad de indeholder, og åbner vinduet Synkronisér.

## Synkronisér

Vinduet Synkronisér viser hver fil, der kun findes på den ene side eller er forskellig, med venstre panels mappe til
venstre. Hver række har en handling: kopiér til højre, kopiér til venstre, slet eller spring over. Vinduet foreslår
en, og menuen *Synkronisér* ændrer den for rækken under markøren eller for alle rækker på én gang.

![Vinduet Synkronisér: tre filer, der er forskellige, hver med den retning, den ville blive kopieret i, samt størrelser og datoer på begge sider](shots/synchronize.svg)

- *Synkronisér*, `F5`, udfører handlingerne og spørger først.
- *Sammenlign filer*, `Enter` eller `F3`, viser rækkens to filer side om side.
- *Sammenlign igen*, `Ctrl+R`, læser begge mapper igen.
- *Vis kun venstre*, *Vis kun højre*, *Vis forskellige* og *Vis ens* vælger, hvilke rækker der vises.
- *Trævisning*, `Ctrl+T`, viser rækkerne som et træ af mapper.
- *Indstillinger* bestemmer, hvordan filer sammenlignes, og angiver en [filmaske](panels.md#filmasker) for, hvilke
  filer der undersøges.

### Indstillinger

*Indstillinger* i vinduet Synkronisér bestemmer, hvad der sammenlignes, og hvordan. *OK* sammenligner begge mapper
igen.

- *Filmaske* vælger de filer, der undersøges; tom sammenligner alt. Mønstre adskilles med `;`. Et `-` foran et
  mønster udelader dets filer, og en `/` efter et angiver mapper: `*.py;-.git/`.
- *Tider er ens* siger, hvor tæt to tider skal ligge: *Præcis, på sekundet*, *Inden for 2 sekunder (FAT)* eller
  *Inden for et minut (FTP)*.
- *Eller præcis en time fra hinanden* regner også tider, der ligger en time fra hinanden, som ens, hvilket et skift
  til eller fra sommertid gør på en FAT-disk.
- *Asymmetrisk: højre bliver en kopi af venstre* foreslår at slette det, kun højre side har, og at kopiere hver fil,
  der er forskellig, til højre, uanset hvilken der er nyest.

## Sammenlign filer

*Fil > Sammenlign filer* viser to filer side om side med deres forskelle markeret. Den tager de to markerede filer i
det aktive panel. Hvis ingen er markeret, tager den filen under markøren og filen med samme navn i det andet panel,
eller, når der ikke er nogen med det navn, filen under det andet panels markør.

![To versioner af en fil side om side, med de ændrede og tilføjede linjer markeret](shots/compare-files.svg)
