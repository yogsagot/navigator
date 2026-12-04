# Lyginimas

## Katalogų palyginimas

*Skydelis > Katalogų palyginimas* palygina dviejų skydelių failus pagal vardą.

![Katalogų palyginimo langas: ką lyginti ir ką daryti su skirtingais failais](shots/compare-directories.svg)

- *Lyginti dydį*, *Lyginti laiką*, *Lyginti atributus* ir *Lyginti turinį* parenka, kas du to paties vardo failus laiko vienodais. Tik *Lyginti turinį* skaito failus, todėl trunka ilgiau.
- *Žymėti* kiekviename skydelyje pažymi failus, neturinčius atitikmens kitame. Pažymėtus failus nukopijavus į kitą pusę, kitas katalogas atnaujinamas.
- *Atžymėti* vietoj to nuima žymėjimą nuo tų failų.
- *Langas, rekursyviai* palygina katalogus su viskuo jų viduje ir atveria sinchronizavimo langą.

## Sinchronizavimas

Sinchronizavimo lange išvardijamas kiekvienas failas, esantis tik vienoje pusėje arba besiskiriantis, kairiojo skydelio katalogas kairėje. Kiekviena eilutė turi veiksmą: kopijuoti į dešinę, kopijuoti į kairę, šalinti arba praleisti. Langas pasiūlo vieną, o meniu *Sinchronizavimas* jį keičia eilutei po žymekliu arba visoms eilutėms iš karto.

![Sinchronizavimo langas: trys besiskiriantys failai, kiekvienas su kryptimi, kuria būtų kopijuojamas, ir dydžiais bei datomis abiejose pusėse](shots/synchronize.svg)

- *Sinchronizavimas*, `F5`, atlieka veiksmus pirma paklausęs.
- *Lyginti failus*, `Enter` arba `F3`, rodo du eilutės failus greta.
- *Lyginti iš naujo*, `Ctrl+R`, iš naujo perskaito abu katalogus.
- *Rodyti tik kairę*, *Rodyti tik dešinę*, *Rodyti skirtingus* ir *Rodyti vienodus* parenka, kurios eilutės išvardijamos.
- *Medžio rodinys*, `Ctrl+T`, išvardija eilutes kaip katalogų medį.
- *Parinktys* nustato, kaip lyginami failai, ir [failų kaukę](panels.md#failų-kaukės), kurie failai nagrinėjami.

### Parinktys

*Parinktys* sinchronizavimo lange nustato, kas lyginama ir kaip. *OK* iš naujo palygina abu katalogus.

- *Kaukė* parenka failus, kurie nagrinėjami; tuščia lygina viską. Šablonai skiriami `;`. `-` prieš šabloną išmeta jo failus, o `/` po šablono nurodo katalogus: `*.py;-.git/`.
- *Laikai vienodi* nurodo, kiek arti turi būti du laikai: *Tiksliai, iki sekundės*, *Per 2 sekundes (FAT)* arba *Per minutę (FTP)*.
- *Arba lygiai valanda skirtumo* taip pat laiko vienodais laikus, besiskiriančius viena valanda, ką FAT diskui padaro vasaros laiko pakeitimas.
- *Asimetriškai: dešinė tampa kairės kopija* siūlo šalinti tai, ką turi tik dešinė pusė, ir kopijuoti į dešinę kiekvieną besiskiriantį failą, kuris bebūtų naujesnis.

## Failų lyginimas

*Failas > Lyginti failus* rodo du failus greta su pažymėtais skirtumais. Jis paima du aktyvaus skydelio pažymėtus failus. Kai nė vienas nepažymėtas, paima failą po žymekliu ir to paties vardo failą kitame skydelyje arba, kai tokio vardo nėra, failą po kito skydelio žymekliu.

![Dvi failo versijos greta, pakeistos ir pridėtos eilutės pažymėtos](shots/compare-files.svg)
