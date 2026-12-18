# Pasjansa Klondike

Igra s kartami za enega igralca. Izberite `≡ > Igre > Pasjansa Klondike`.

## Pravila

Kup kart se razdeli v sedem stolpcev, zadnja karta vsakega je obrnjena z licem navzgor; ostanek je talon zgoraj
levo. Vseh 52 kart prestavite na štiri ciljne kupe zgoraj desno: vsak se začne z asom in gradi navzgor v eni barvi do
kralja.

- V stolpcih se karta položi na karto, ki je za eno višja in druge barve (rdeča 7 na črno 8). Tako zgrajeno zaporedje
  se premika skupaj.
- Na prazen stolpec gre le kralj (s tem, kar je zgrajeno na njem).
- Ko se karte stolpca, obrnjene z licem navzgor, odstranijo, se karta pod njimi obrne.
- Talon deli na odložni kup ob sebi, po eno karto ali po tri (glejte *Nastavitve igre*); igrati je mogoče le z
  vrhnjo karto odložnega kupa. Ko je talon prazen, vzame odložni kup nazaj in deli znova.

## Igranje

Z miško: kliknite karto, da jo vzamete skupaj s kartami na njej; kliknite kup, da jih odložite tja. Klik na talon
vleče. Dvojni klik pošlje karto na njen ciljni kup.

| Tipka | Kaj naredi |
|---|---|
| `Left`, `Right` | Premakne kazalec od kupa do kupa |
| `1`–`7` | Skoči na ta stolpec |
| `Up`, `Down` | V stolpcu karta, ki jo vzamete (in z njo tiste pod njo) |
| `Enter` | Vzame ali odloži na kup pod kazalcem |
| `Esc` | Vrne, kar ste vzeli (če niste vzeli ničesar: zapre okno) |
| `Space` | Vleče iz talona |
| `F`, `Ins` | Pošlje karto pod kazalcem na njen ciljni kup |
| `Ctrl+Z`, `Alt+Backspace` | Razveljavi |
| `F3` | Odloži ostale: ko so vse karte obrnjene z licem navzgor, gre vse preostalo navzgor samo |
| `F2` | Novo deljenje |
| `F4` | Rezultati |
| `F5` | Nastavitve igre |

Kar ste vzeli, je prikazano rumeno. Karte stolpca, obrnjene z licem navzdol, so zložene v eno karto z njihovim
številom na njej. Poteze in čas so prikazani nad mizo; ura se zažene z vašo prvo potezo in se ustavi, kadar ste v
drugem oknu.

## Rezultati

Za vsak način vlečenja: odigrana in dobljena deljenja, najhitrejša zmaga in zmaga z najmanj potezami. Deljenje velja
za odigrano, ko ste v njem naredili potezo.

## Nastavitve igre

*Vlečenje*: *Po eno karto* ali *Po tri karte (težje)*. OK deli znova. Hrani se v `navigator.ini` kot `draw` pod
`[plugin_klondike]`.
