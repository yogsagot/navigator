# Pregledovalnik

`F3` prikaže datoteko pod kazalcem, ne da bi jo spremenil. Odpre se takoj, ne glede na to, kako velika je datoteka.

![Pregledovalnik na datoteki Python, njeno besedilo je obarvano, mesto v datoteki pa je na spodnjem okvirju](shots/viewer.svg)

## Tipke

| Tipka | Kaj naredi |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Pomik |
| `F2` | Prelomi dolge vrstice ali preneha lomiti |
| `F4` | Preklop med besedilom, šestnajstiškim prikazom (hex) in izpisom (dump) |
| `F5` | Skok na naslov |
| `F6` | Spremeni filter znakov |
| `F7` | Iskanje; `Shift+F7` išče znova, `Ctrl+F7` nazaj |
| `Shift+F3` | Prikaže datoteko Markdown, HTML ali podobno izrisano ali kot njeno izvorno besedilo |
| `Shift+F4` | Uredi datoteko |
| `Shift+F5` | Shrani datoteko pod drugim imenom |
| `Shift+F6` | Izbere kodiranje, v katerem se besedilo bere |
| `Ctrl+T` | Spremlja konec datoteke, ki raste |
| `Ctrl+G` | Pokaže samo vrstice, ki ustrezajo besedilu |
| `Alt+PgDn` | Prikaže seznam prej ogledanih datotek |
| `Esc`, `F3` | Zapre pregledovalnik |

![Ista datoteka v načinu hex: odmik, bajti in znaki, ki jih predstavljajo](shots/viewer-hex.svg)

Isti ukazi so v meniju *Ogled*, ki je v menijski vrstici, dokler je pregledovalnik odprt.

V načinu hex lahko spreminjate bajte: nanje vtipkajte šestnajstiške števke ali pritisnite `Tab` in vtipkajte znake.
`Shift+F2` zapiše spremembe v datoteko.

## Odpiranje datoteke

| Tipka ali ukaz | Kaj naredi |
|---|---|
| `F3`, *Datoteka > Ogled > Kot je* | Prikaže datoteko pod kazalcem tako, kot se njena vrsta najbolje prikaže, glejte spodaj |
| `Alt+F3`, *Datoteka > Ogled > Drug pregledovalnik* | Prikaže jo v Navigatorjevem pregledovalniku, nikoli kot tabelo, arhiv ali s programom iz `viewers.ini` |
| *Datoteka > Ogled > Kot besedilo*, *Kot heks* | Odpre pregledovalnik v načinu besedila ali hex |
| *Datoteka > Ogled > Kot zbirko podatkov* | Odpre datoteko dBase ali SQLite kot [tabelo](#tabele), ne glede na njeno ime |
| *Datoteka > Ogled > Kot preglednico* | Odpre datoteko CSV ali TSV kot tabelo |
| *Datoteka > Ogled > Odpri...* | Prikaže datoteko, ki jo izberete v [pogovornem oknu za datoteke](dialogs.md#izbira-datoteke), upravitelj datotek ni potreben |
| `Alt+PgDn` | Prikaže datoteko s seznama prej ogledanih datotek |

`F3` odpre datoteko dBase, SQLite ali CSV kot tabelo, arhiv pa odpre, tako kot `Enter`. Sicer, če `viewers.ini`
za datoteko določa program, jo prikaže ta program ([povezave datotek](user-menu.md#povezave-datotek)); drugače
jo prikaže Navigatorjev pregledovalnik. Če je v nastavitvah na strani [Sistem](settings.md#sistem) polje
*Notranji pregledovalnik* odkljukano, `F3` zažene program iz `viewers.ini`, sicer `$PAGER`.

`F3` na mapi prešteje velikost vsega, kar je v njej.

## Kaj prikaže posebej

Nekatere datoteke se prikažejo kot nekaj drugega kot njihovo besedilo. `Shift+F3` ali *Ogled > Izrisani prikaz*
preklopi med tem in lastnim besedilom datoteke; oznaka na spodnjem okvirju, na primer `{Markdown}`, je prečrtana,
dokler vidite besedilo, preklopi pa tudi klik nanjo.

![Datoteka Markdown, prikazana kot stran: podčrtan naslov, odstavek, seznam z oznakami in tabela, na spodnjem okvirju pa {Markdown}](shots/markup-view.svg)

- **Markdown in HTML** se prikažejo kot stran: naslovi, seznami, tabele, citati in bloki kode so
  razporejeni, odstavki pa prelomljeni na širino okna. Terminal lahko odpre povezavo na strani.
  Iskanje s `F7` išče po besedilu same datoteke in pokaže mesto na strani.
- Z [vtičnikom](plugins.md) *documents* se kot stran prikažejo tudi **datoteke reStructuredText, EPUB, Word in OpenDocument**,
  **PDF** pa kot besedilo, stran za stranjo: slike v njem so izpuščene, `F7` pa ne najde besedila v PDF, ker je
  zapakirano v datoteki.
- **ANSI grafika** (`.ans`) se nariše v lastnih barvah, tako kot jo je risal zaslon DOS ali BBS: bloki in črte iz
  kodne strani 437, šestnajst barv VGA in premiki kazalke. `Shift+F3` namesto tega pokaže njene krmilne kode.
- **Slika** se nariše kot slika na terminalu, ki to zmore, prek kittyjevega grafičnega protokola ali sixel.
  Večina vrst slik potrebuje paket Python Pillow (`pip install navigator-fm[images]`); brez njega se nariše
  samo PNG na kittyju. Drugje se prikažejo bajti slike. `--graphics` v [ukazni vrstici](command-line.md#barve-in-znaki)
  določi, kaj terminal zmore, kadar poizvedba ne uspe.
- **JSON, YAML, TOML, XML in seznami lastnosti** se odprejo kot besedilo, `Shift+F3` pa jih prikaže kot
  [drevo podatkov](#drevo-podatkov).
- **Datoteke dBase, SQLite in CSV** se odprejo kot [tabela](#tabele) zapisov v lastnem oknu.

Datoteka, večja od 4 MB, ali slika, večja od 64 MB, se prikaže kot besedilo. Nastavitve
[Vrste pregledov](settings.md#vrste-pregledov) določajo, katere vrste se prikažejo posebej in po katerih maskah datotek.

## Hitri ogled

`Ctrl+Q` prikaže datoteko pod kazalcem na mestu druge plošče in sledi kazalcu, ko se premika. `Tab` prenese
tipkovnico v ogled, kjer delujejo tipke pregledovalnika.

![Hitri ogled na mestu desne plošče: besedilo datoteke LICENSE pod kazalcem leve plošče](shots/quick-view.svg)

## Iskanje

`F7` išče po datoteki. `Shift+F7` išče znova, `Ctrl+F7` pa nazaj.

![Pregledovalnikovo okno za iskanje: besedilo, isto besedilo kot bajti hex, možnosti in smer](shots/viewer-find.svg)

- *Išči* je besedilo, ki ga iščete. *Hex* je isto iskanje, zapisano kot bajti v šestnajstiških števkah; vtipkajte
  v vrstico, ki bolj ustreza temu, kar iščete.
- *Razlikuj velikost črk* loči velike črke od malih.
- *Cele besede* preskoči besedilo, kjer je del daljše besede.
- *Smer*: *Naprej* proti koncu datoteke ali *Nazaj* proti njenemu začetku.

Iskanje po veliki datoteki prikazuje napredek, konča pa ga *Ustavi*, `Esc` ali `Enter`.

## Skok na naslov

`F5` v načinu hex vpraša po *Naslovu*, to je položaju v datoteki, zapisanem šestnajstiško, in pokaže datoteko od tam.

## Filtriranje vrstic

`Ctrl+G` ali *Ogled > Filtriraj vrstice* pokaže samo vrstice, ki vsebujejo besedilo.

![Okno Filtriraj vrstice: besedilo error ter možnosti Regularni izraz, Razlikuj velikost črk in Obrni](shots/filter-lines.svg)

- *Regularni izraz* vzame besedilo kot regularni izraz.
- *Razlikuj velikost črk* loči velike črke od malih.
- Možnost *Obrni (vrstice, ki se ne ujemajo)* pokaže vrstice, ki besedila ne vsebujejo.

## Drevo podatkov

`Shift+F3` na datoteki JSON, YAML, TOML, XML ali na seznamu lastnosti prikaže njene podatke kot drevo, ponovni
`Shift+F3` pa vrne besedilo. Vrstica na dnu je pot vozlišča pod kazalcem.

![Drevo podatkov datoteke JSON: njeni ključi in vrednosti, odprti veji panels in servers ter .panels, pot vozlišča pod kazalcem, na dnu](shots/data-tree.svg)

| Tipka | Kaj naredi |
|---|---|
| `F7` | Išče po ključih in vrednostih; `Shift+F7` išče znova |
| `Ctrl+S` | Najde ključ med tipkanjem |
| `Ctrl+Ins` | Kopira pot vozlišča v odložišče |
| `Ctrl+Shift+C` | Kopira vrednost vozlišča v odložišče |
| `Shift+F4` | Uredi datoteko |
| `Esc` | Zapre okno |

Meni *Podatki* ima iste ukaze in še *Razširi vse*.

## Iskanje po tabeli

`F7` v tabeli išče po zapisih besedilo. `Shift+F7` iskanje ponovi.

- *Besedilo* je besedilo, ki ga iščete.
- *Razlikuj velikost črk* loči velike črke od malih.
- *Obseg*: *V polju kazalke* išče samo v stolpcu, v katerem je kazalec, *V vseh poljih* v vsakem stolpcu.
- *Smer*: *Naprej* od kazalca proti zadnjemu zapisu, *Nazaj* proti prvemu ali *Cel obseg* od prvega zapisa naprej.

## Tabele

Datoteka dBase, SQLite ali CSV se odpre kot tabela zapisov.

![Datoteka CSV kot tabela: glava s petimi stolpci in osem zapisov, na spodnjem okvirju pa 1/8](shots/table-view.svg)

- `F2` pokaže zgradbo tabele: njena polja in njihove vrste.
- `F3` na polju z opombo pokaže besedilo opombe v oknu, kjer delujejo tipke pregledovalnika.
- `F6` na datoteki SQLite vpraša po poizvedbi. Izvede se samo poizvedba, ki bere; datoteka se nikoli ne spremeni.
- `Shift+F6` na datoteki CSV ali TSV določi, kako se razreže na celice: *Ločilo* (*Vejica*, *Podpičje*, *Tab*,
  *Cev* ali *Drugo* z znakom, vtipkanim ob njem), ali je *Prva vrstica glava*, in *Kodiranje*.
