# Šifravimas

*Failas > Koduotė > Šifravimas* šifruoja ir išifruoja failus naudodamas GnuPG (`gpg`) arba `age`. Neįdiegta programa pilkinama.

![Failų šifravimo langas: programa, slaptafrazė arba gavėjų raktai ir dvi parinktys](shots/encryption.svg)

*Šifruoti* veikia su pažymėtais failais ir visu pažymėtų katalogų turiniu. Kiekvienas failas įrašomas šalia savęs kaip `NAME.gpg` arba `NAME.age`.

- *Programa* yra *GnuPG (gpg)* arba *age*.
- *Šifruoti kam*: *Slaptafrazė*, įvedama du kartus, arba *Gavėjų raktai*. Gavėjai skiriami tarpais: gpg atveju raktų ID ar kontroliniai kodai, age atveju raktai ar raktų failai. *Raktai...* parenka iš gpg raktų.
- *ASCII armor* įrašo užšifruotus failus kaip tekstą; gpg juos pavadina `NAME.asc`.
- *Šalinti originalus* pašalina kiekvieną failą, kai įrašoma jo užšifruota kopija.

*Išifruoti* veikia su pažymėtais užšifruotais failais arba failu po žymekliu ir kiekvieną įrašo šalia savęs be galūnės esančiu vardu. Slaptafrazės paprašoma tik tada, kai failui jos reikia, ir vieną kartą visiems.
