# Primerjanje

## Primerjava map

*Plošča > Primerjaj mape* primerja datoteke obeh plošč po imenu.

![Pogovorno okno Primerjaj mape: kaj primerjati in kaj storiti z datotekami, ki se razlikujejo](shots/compare-directories.svg)

- *Primerjaj velikost*, *Primerjaj čas*, *Primerjaj atribute* in *Primerjaj vsebino* določajo, kaj poskrbi, da se
  dve datoteki z istim imenom štejeta za enaki. Samo *Primerjaj vsebino* bere datoteke in traja dlje.
- *Izberi* v vsaki plošči označi datoteke, ki nimajo para v drugi. S kopiranjem označenih datotek čez se druga mapa
  posodobi.
- *Prekliči izbiro* namesto tega odstrani oznake s teh datotek.
- *Okno, rekurzivno* primerja mapi z vsem, kar je v njiju, in odpre okno Uskladi.

## Uskladi

Okno Uskladi navaja vsako datoteko, ki je samo na eni strani ali se razlikuje; mapa leve plošče je na levi. Vsaka
vrstica ima dejanje: kopiraj v desno, kopiraj v levo, izbriši ali preskoči. Okno predlaga eno, meni *Uskladi* pa ga
spremeni za vrstico pod kazalcem ali za vse vrstice naenkrat.

![Okno Uskladi: tri datoteke, ki se razlikujejo, vsaka s smerjo kopiranja ter velikostmi in datumi na obeh straneh](shots/synchronize.svg)

- *Uskladi*, `F5`, izvede dejanja, a prej vpraša.
- *Primerjaj datoteke*, `Enter` ali `F3`, prikaže obe datoteki vrstice druga ob drugi.
- *Primerjaj znova*, `Ctrl+R`, znova prebere obe mapi.
- *Pokaži samo levo*, *Pokaži samo desno*, *Pokaži različno* in *Pokaži enako* določajo, katere vrstice so navedene.
- *Drevo*, `Ctrl+T`, prikaže vrstice kot drevo map.
- *Možnosti* določajo, kako se datoteke primerjajo, in [masko datotek](panels.md#datotečne-maske), ki pove, katere
  datoteke se upoštevajo.

### Možnosti

*Možnosti* v oknu Uskladi določajo, kaj se primerja in kako. *OK* znova primerja obe mapi.

- *Maska* izbere datoteke, ki se upoštevajo; prazna primerja vse. Vzorci so ločeni z `;`. `-` pred vzorcem izpusti
  njegove datoteke, `/` za njim pa poimenuje mape: `*.py;-.git/`.
- *Časi so enaki* pove, kako blizu morata biti si dva časa: *Natančno, na sekundo*, *Znotraj 2 sekund (FAT)* ali
  *Znotraj minute (FTP)*.
- *Ali natanko uro narazen* šteje za enaka tudi časa, ki sta narazen natanko eno uro, kar se zgodi disku FAT ob
  spremembi poletnega časa.
- *Asimetrično: desno postane kopija levega* predlaga brisanje tistega, kar ima samo desna stran, in kopiranje vsake
  datoteke, ki se razlikuje, v desno, ne glede na to, katera je novejša.

## Primerjava datotek

*Datoteka > Primerjaj datoteke* prikaže dve datoteki druga ob drugi z označenimi razlikami. Vzame dve označeni
datoteki aktivne plošče. Če ni označena nobena, vzame datoteko pod kazalcem in datoteko z istim imenom v drugi
plošči, ali, če je ni, datoteko pod kazalcem druge plošče.

![Dve različici datoteke druga ob drugi, spremenjene in dodane vrstice so označene](shots/compare-files.svg)
