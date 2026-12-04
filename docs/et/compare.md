# Võrdlemine

## Kataloogide võrdlus

*Paneel > Kataloogide võrdlus* võrdleb kahe paneeli faile nime järgi.

![Kataloogide võrdluse aken: mida võrrelda ja mida teha erinevate failidega](shots/compare-directories.svg)

- *Võrdle suurust*, *Võrdle aega*, *Võrdle atribuute* ja *Võrdle sisu* valivad, mis teeb kaks sama nimega faili
  samaks. Ainult *Võrdle sisu* loeb faile ja võtab kauem aega.
- *Vali* märgib mõlemas paneelis failid, millel pole teises vastet. Märgitud failide kopeerimine üle toob teise
  kataloogi ajakohaseks.
- *Tühista valik* eemaldab nendelt failidelt hoopis märgi.
- *Aken, rekursiivselt* võrdleb kataloogid koos kogu nende sisuga ja avab sünkroonimise akna.

## Sünkroonimine

Sünkroonimise aken loetleb kõik failid, mis on ainult ühel poolel või erinevad, vasaku paneeli kataloog vasakul.
Igal real on toiming: kopeeri paremale, kopeeri vasakule, kustuta või jäta vahele. Aken pakub ühe ja menüü
*Sünkroonimine* muudab seda kursori all oleva rea jaoks või kõigi ridade jaoks korraga.

![Sünkroonimise aken: kolm erinevat faili, igaühel suund, kuhu seda kopeeritaks, ning suurused ja kuupäevad mõlemal poolel](shots/synchronize.svg)

- *Sünkrooni*, `F5`, viib toimingud täide, küsides enne.
- *Võrdle faile*, `Enter` või `F3`, näitab rea kahte faili kõrvuti.
- *Võrdle uuesti*, `Ctrl+R`, loeb mõlemad kataloogid uuesti.
- *Näita ainult vasakut*, *Näita ainult paremat*, *Näita erinevaid* ja *Näita samaseid* valivad, milliseid ridu
  loetletakse.
- *Puuvaade*, `Ctrl+T`, loetleb read kataloogide puuna.
- *Valikud* määrab, kuidas faile võrreldakse, ja [failimaski](panels.md#failimaskid), milliseid faile vaadatakse.

### Valikud

*Valikud* sünkroonimise aknas määrab, mida ja kuidas võrreldakse. *OK* võrdleb mõlemat kataloogi uuesti.

- *Mask* valib failid, mida vaadatakse; tühi võrdleb kõike. Mustrid eraldatakse märgiga `;`. `-` mustri ees jätab
  selle failid välja ja `/` mustri järel nimetab kataloogid: `*.py;-.git/`.
- *Ajad on samad* ütleb, kui lähedal peavad kaks aega olema: *Täpselt, sekundini*, *2 sekundi piires (FAT)* või
  *Minuti piires (FTP)*.
- *Või täpselt tunni vahega* võtab samadeks ka ajad, mis on tunni vahega, mida suveajale üleminek FAT-kettaga teeb.
- *Asümmeetriline: parem saab vasaku koopiaks* pakub kustutada selle, mis on ainult paremal poolel, ja kopeerida
  paremale iga erineva faili, olenemata sellest, kumb on uuem.

## Failide võrdlus

*Fail > Võrdle faile* näitab kahte faili kõrvuti, nende erinevused märgitud. See võtab aktiivse paneeli kaks märgitud
faili. Kui ühtegi pole märgitud, võtab see kursori all oleva faili ja sama nimega faili teisest paneelist või, kui
sellist nime pole, faili teise paneeli kursori all.

![Faili kaks versiooni kõrvuti, muudetud ja lisatud read märgitud](shots/compare-files.svg)
