# Klávesy a farby

## Klávesové skratky

*Možnosti > Konfigurácia > Klávesové skratky* mení, ktorý kláves čo robí. Klávesy sú vypísané v častiach, každá
pre jedno miesto, kde fungujú: všade, správca súborov, editor, prehliadač, dialógové okná a podobne.

![Okno Klávesové skratky: vľavo časti, príkazy jednej z nich s ich klávesmi a vpravo tlačidlá](shots/key-bindings.svg)

Vyberte príkaz a stlačte kláves, ktorý mu chcete dať.

*Uložiť* zapíše celú sadu do súboru a *Načítať* jednu prečíta. Navigator sa dodáva so štyrmi sadami: vlastnou
predvolenou a sadami podľa WordStar, DOS Navigator 1.51 a Emacs.

Skratky sa ukladajú do súboru `keybindings.ini` v konfiguračnom adresári. Klávesy, ktoré pohybujú kurzorom v
zoznamoch a v texte, sú pevné.

## Farby

*Možnosti > Farby* mení farby používaného motívu.

![Okno Farby: vybraná skupina Panel súborov, jej položky, farby popredia a pozadia, atribúty a ukážka textu](shots/colors.svg)

- *Skupina* a *Položka* vyberajú, čo sa vyfarbí.
- *Popredie* a *Pozadie* vyberajú zo šestnástich farieb; riadky vedľa nich prijmú ľubovoľnú farbu, ako názov
  alebo ako `#rrggbb`.
- Päť políčok nastavuje tučné, tlmené, kurzívu, podčiarknutie a inverzné zobrazenie. Políčko so znakom `?`
  ponechá atribút tak, ako ho položka zdedí.

Obrazovka sleduje zmeny, ako ich robíte. *OK* ponechá zmeny pre tento motív; *Zrušiť* všetko vráti.

*Uložiť paletu* uloží farby ako váš vlastný motív, ktorý potom nájde `--theme` a *Načítať paletu*. *Načítať
paletu* prevezme farby iného motívu.

Ak chcete použiť iný motív, spustite Navigator s `--theme NAME`; `--list-themes` vypíše ich názvy.
