# Okna

Upravitelji datotek, pregledovalniki, urejevalniki in orodja se odprejo vsak v svojem oknu na namizju. Meni
*Okno* jih razporeja.

## Delo z okni

| Tipka | Kaj naredi |
|---|---|
| `F9` | Gre v naslednje okno |
| `Shift+F9` | Gre v prejšnje okno |
| `Alt+0` | Našteje okna |
| `Alt+Z` | Razširi okno na celo namizje in nazaj |
| `Ctrl+F5` | Premakne okno s puščicami ali mu spremeni velikost s `Shift` in puščicami; `Enter` ga pusti, `Esc` ga vrne |
| `Ctrl+F4` | Zapre okno |

*Okno > Tlakuj* in *Kaskadno* razporedita vsa okna naenkrat, *Zapri vse* pa jih zapre. Z miško okno povlečete za
zgornji rob, velikost mu spremenite z desnim spodnjim vogalom, s klikom na okno pa ga prinesete naprej.

Vsako okno ima številko, prikazano na seznamu oken.

## Dva pogleda enega besedila

*Okno > Nov pogled* ali *Urejevalnik > Datoteka > Nov pogled* odpre drugo okno z besedilom sprednjega
urejevalnika. Obe prikazujeta isto besedilo: kar vtipkate v enem, se pojavi v drugem, imata pa skupno
zgodovino razveljavitev in skupno shranjevanje. Vsako ima svoj kazalec, pomikanje in blok, tako da lahko delate
na dveh mestih dolge datoteke hkrati.

## Postopki v ozadju

Kopiranje, premik ali brisanje lahko pošljete v ozadje z *Ozadje* v njegovem oknu napredka. Odstotek v menijski
vrstici nato pokaže, kako daleč je, `?` pa, da čaka na odgovor. *Okno > Postopek v ozadju* ali klik na odstotek
ponovno prikaže okno napredka; če teče več postopkov, jih najprej našteje, najstarejšega prvega, s kazalcem na
tistem, ki čaka na odgovor.

## Shranjevanje namizja

*Možnosti > Shrani namizje* shrani odprta okna: vsak upravitelj datotek z mapami, pogledi in razvrščanjem
njegovih plošč, vsak urejevalnik z datoteko in mestom, vsak pregledovalnik z datoteko in mestom, vsako tabelo z
njenim zapisom, okno z drevesom, okno Nosilci, kalkulator, koledar in položaj vsakega okna. *Možnosti > Naloži
namizje* zapre trenutno odprta okna in postavi shranjena nazaj; aktivna plošča ostane v mapi, v kateri je zdaj,
razen če je *Ohrani mapo* označeno na strani [Zagon](settings.md#zagon) v nastavitvah. Če je tam označeno
*Samodejno shrani namizje*, se namizje shrani ob izhodu in ob naslednjem zagonu postavi nazaj; mape, podane v
[ukazni vrstici](command-line.md), prevladajo nad shranjenimi.

## Seznam oken

`Alt+0` ali *Okno > Seznam* našteje odprta okna, sprednje prvo.

![Okno Upravitelj oken s štirimi okni: urejevalnik, pregledovalnik, kalkulator in upravitelj datotek](shots/window-list.svg)

- *OK* ali `Enter` gre v okno pod kazalcem.
- Številka gre neposredno v okno s to številko.
- *Zapri* zapre okno pod kazalcem. Seznam ostane odprt, tako da lahko zaprete več oken.
- *Prekliči* pusti vse, kot je.

## Paleta ukazov

`Alt+Shift+P` ali *Paleta ukazov* v meniju `≡` našteje vsak ukaz, ki velja tam, kjer ste: ukaze menijev, med
njimi tiste aktivnega okna, in ukaze, ki jih zažene samo tipka. Vsak je prikazan s tipko, ukaz, ki ga zdaj ni
mogoče zagnati, pa je zatemnjen.

![Paleta ukazov z vpisanim 'copy' in tremi ukazi, ki ustrezajo](shots/command-palette.svg)

Vtipkajte nekaj črk ukaza po vrsti, da zožite seznam. `Enter` zažene ukaz pod kazalcem, `Esc` pa zapre seznam.
