# Petnajst

Uganka z drsnimi ploščicami: oštevilčene ploščice v kvadratu z enim praznim mestom, ki jih je treba s premikanjem
vrniti po vrsti, 1 zgoraj levo in prazno mesto spodaj desno. Izberite `≡ > Igre > Petnajst`.

## Igranje

- Puščična tipka potisne v prazno mesto ploščico, ki je ob njem: `Left` premakne ploščico desno od praznega mesta v
  levo.
- Klik na katero koli ploščico v vrstici ali stolpcu praznega mesta premakne njo in ploščice med njo in praznim
  mestom, vsako za eno mesto.
- Ploščica, ki je že na svojem mestu, je narisana v drugi barvi.

Poteze in čas so prikazani nad ploščo. Ura se zažene s prvo potezo in se ustavi, kadar ste v drugem oknu. Vsako
mešanje je rešljivo.

| Tipka | Kaj naredi |
|---|---|
| `F2` | Nova igra |
| `F4` | Najboljši rezultati |
| `F5` | Nastavitve igre |
| `Esc` | Zapre okno |

Isto je v meniju okna *Igra* in v njegovem priročnem meniju (desni klik).

## Najboljši rezultati

Za vsako velikost plošče se hrani deset najboljših iger: najmanj potez najprej, čas ob njih. Igra, ki je dovolj
dobra za seznam, vas vpraša za ime.

## Nastavitve igre

Velikost plošče: 3 × 3 (osem ploščic), 4 × 4 (klasična petnajstica), 5 × 5 ali 6 × 6. OK na njej začne novo igro.
Hrani se v `navigator.ini` kot `size` pod `[plugin_fifteen]`.
