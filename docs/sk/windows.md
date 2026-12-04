# Okná

Správcovia súborov, prehliadače, editory a nástroje sa otvárajú každý vo vlastnom okne na pracovnej ploche.
Ponuka *Okno* ich usporiada.

## Práca s oknami

| Kláves | Čo robí |
|---|---|
| `F9` | Prejde na nasledujúce okno |
| `Shift+F9` | Prejde na predchádzajúce okno |
| `Alt+0` | Zobrazí zoznam okien |
| `Alt+Z` | Zväčší okno na celú pracovnú plochu a späť |
| `Ctrl+F5` | Presunie okno šípkami, alebo mu zmení veľkosť pomocou `Shift` a šípok; `Enter` ho tam ponechá, `Esc` ho vráti |
| `Ctrl+F4` | Zavrie okno |

*Okno > Vedľa seba* a *Kaskáda* usporiadajú všetky okná naraz a *Zavrieť všetko* ich zavrie všetky. Myšou okno
presuniete ťahaním za jeho horný okraj, veľkosť zmeníte pravým dolným rohom a kliknutím na okno ho preniesiete
dopredu.

Každé okno má číslo, ktoré sa zobrazuje v zozname okien.

## Dve zobrazenia jedného textu

*Okno > Nové zobrazenie*, alebo *Editor > Súbor > Nové zobrazenie*, otvorí druhé okno s textom editora v
popredí. Obe zobrazujú ten istý text: čo napíšete v jednom, objaví sa v druhom, a majú spoločnú históriu vrátenia
zmien a jedno uloženie. Každé má vlastný kurzor, posúvanie a blok, takže môžete pracovať na dvoch miestach
dlhého súboru naraz.

## Operácie na pozadí

Kopírovanie, presun alebo odstránenie možno poslať na pozadie tlačidlom *Pozadie* v jeho okne priebehu. Percento
na lište ponúk potom ukazuje, ako ďaleko operácia je, a znak `?`, že čaká na odpoveď. *Okno > Operácia na
pozadí*, alebo kliknutie na percento, okno priebehu znova zobrazí; ak beží viac operácií, najprv ich vypíše,
najstaršiu prvú, s kurzorom na tej, ktorá čaká na odpoveď.

## Uloženie pracovnej plochy

*Možnosti > Uložiť pracovnú plochu* uchová otvorené okná: každého správcu súborov s adresármi, zobrazeniami a
zoradením jeho panelov, každý editor so súborom a miestom, každý prehliadač so súborom a miestom, každú tabuľku
s jej záznamom, okno stromu, okno Zväzky, kalkulačku, kalendár a polohu každého okna. *Možnosti > Načítať
pracovnú plochu* zatvorí práve otvorené okná a vráti uchované; aktívny panel zostane v adresári, v ktorom je
teraz, pokiaľ nie je na stránke [Spustenie](settings.md#spustenie) v nastaveniach začiarknuté *Zachovať adresár*.
Keď je tam začiarknuté *Auto uložiť pracovnú plochu*, pracovná plocha sa pri ukončení uloží a pri ďalšom
spustení vráti; adresáre zadané na [príkazovom riadku](command-line.md) majú prednosť pred uloženými.

## Zoznam okien

`Alt+0`, alebo *Okno > Zoznam*, vypíše otvorené okná, okno v popredí prvé.

![Okno Správca okien so zoznamom štyroch okien: editor, prehliadač, kalkulačka a správca súborov](shots/window-list.svg)

- *OK*, alebo `Enter`, prejde na okno pod kurzorom.
- Číslica prejde priamo na okno s týmto číslom.
- *Zavrieť* zavrie okno pod kurzorom. Zoznam zostane otvorený, takže môžete zavrieť niekoľko okien.
- *Zrušiť* nechá všetko tak, ako je.

## Paleta príkazov

`Alt+Shift+P`, alebo *Paleta príkazov* v ponuke `≡`, vypíše každý príkaz, ktorý sa tam, kde ste, dá použiť:
položky ponúk, vrátane ponuky aktívneho okna, a príkazy, ktoré spúšťa iba kláves. Každý je zobrazený so svojím
klávesom a ten, ktorý sa teraz nedá spustiť, je zašednutý.

![Paleta príkazov s napísaným slovom copy a tromi zodpovedajúcimi príkazmi](shots/command-palette.svg)

Napísaním niekoľkých písmen príkazu v poradí zúžite zoznam. `Enter` spustí príkaz pod kurzorom a `Esc` zoznam
zavrie.
