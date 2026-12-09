# Orodja

## Seznam procesov

*Orodja > Seznam procesov* prikaže tekoče procese.

![Okno Seznam procesov: osem procesov z uporabnikom, stanjem, deležem CPE, pomnilnikom in ukazom](shots/process-list.svg)

| Tipka | Kaj naredi |
|---|---|
| Tipkanje, `F4` | Filtrira seznam na procese, katerih ukaz, ime, uporabnik ali številka vsebuje besedilo; `Esc` ga počisti |
| `Ctrl+T` | Prikaže procese kot drevo staršev in otrok |
| `Ctrl+H` | Prikaže samo vaše procese |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Razvrsti po številki, uporabniku, stanju, obremenitvi CPE, pomnilniku, ukazu |
| `Left`, `Right` | Pomik dolgih ukazov |
| `F3` | Prikaže podrobnosti procesa |
| `F7` | Pošlje signal, ki ga izberete |
| `F8`, `Del` | Konča proces, po vprašanju |
| `Ctrl+R` | Znova prebere seznam |

Klik na naslov stolpca razvrsti po njem. Kadar je signal zavrnjen zaradi pomanjkanja dovoljenj, se vam ponudi, da
ga pošljete kot root.

## Storitve

*Orodja > Storitve* našteje storitve sistema in jih upravlja prek systemd, OpenRC, runit ali SysVinit.

![Okno Storitve: sedem enot z njihovim stanjem in podatkom, ali se zaženejo ob zagonu](shots/services.svg)

| Tipka | Kaj naredi |
|---|---|
| `Enter` | Prikaže podrobnosti storitve |
| `F3` | Prikaže njen dnevnik in mu sledi |
| `F4` | Uredi njeno konfiguracijo |
| `F5`, `F6`, `F7` | Zaženi, ponovno zaženi, ponovno naloži |
| `F8`, `Del` | Ustavi, po vprašanju |
| `Ctrl+E`, `Ctrl+D` | Omogoči in onemogoči zagon ob zagonu sistema |
| `Ctrl+U` | Prikaže vaše storitve |
| `Ctrl+A` | Prikaže enote vseh vrst |
| `Ctrl+S` | Filtrira seznam |
| `Ctrl+R` | Znova prebere seznam |

Za spremembo sistemske storitve je običajno potreben root, kar se vam ponudi.

## Nadzor sistema

*Orodja > Nadzor sistema* prikaže obremenitev vsakega procesorja, uporabljeni pomnilnik in izmenjalni prostor ter
temperature in hitrosti ventilatorjev, ki jih sporoča računalnik.

![Okno Nadzor sistema: stolpec za vsak procesor, pomnilnik in izmenjalni prostor ter dve temperaturi](shots/system-monitor.svg)

## Urejanje okolja

*Orodja > Uredi okolje* prikaže okoljske spremenljivke, ki jih dobijo programi, zagnani iz Navigatorja, in vam jih
omogoča spreminjati.

![Urejevalnik okoljskih spremenljivk: spremenljivke na seznamu in vrednost tiste pod kazalcem](shots/environment.svg)

- *Spremenl.* našteje imena. Vrednost tiste pod kazalcem je v vrstici *Vrednost*, kjer jo lahko urejate.
- *Preimenuj* da spremenljivki drugo ime.
- *Dodaj* doda novo spremenljivko.
- *Izbriši* odstrani spremenljivko pod kazalcem.
- *OK* obdrži spremembe; *Prekliči* jih vse zavrže.

Spremembe od tedaj dosežejo programe, ki jih zažene Navigator: zunanji pregledovalnik in urejevalnik, ukaze
uporabniškega menija in lupino v konzoli. Trajajo, dokler ne zapustite Navigatorja.

## Podatki o sistemu

*Orodja > Podatki o sistemu* prikaže, kaj je računalnik: *Matična plošča* in procesor, *Diskovni pogoni*,
*Pomnilnik* ter pod *Drugo* sistem, njegovo jedro, ime gostitelja in čas delovanja.

![Okno Podatki o sistemu: matična plošča, diski, pomnilnik in sistem](shots/system-information.svg)

## Koledar

*Orodja > Koledar* prikaže mesec z označenim današnjim dnem. Pod tedni je dan pod kazalcem izpisan v zapisu
datuma nastavitev [Država](settings.md#država).

![Okno Koledar z januarjem 2026](shots/calendar.svg)

| Tipka | Kaj naredi |
|---|---|
| Puščice | Premik z dneva na dan |
| `PgUp`, `PgDn` | Prejšnji in naslednji mesec |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Prejšnje in naslednje leto |
| `M`, `Y` | Izbere mesec ali leto s seznama |
| `T` | Skok na današnji dan; tudi gumb *Na današnji datum* |
| `C` | Preklop med drugim koledarjem in gregorijanskim |
| `Esc` | Zapre koledar |

Meni *Koledar* ima iste ukaze in še dva. *Koledarski sistem* prikaže mesec v drugem koledarju, na primer
hebrejskem, islamskem ali perzijskem. *Prikaz koledarja* določa, kaj se prikaže ob gregorijanskem mesecu: samo
njegov mesec, dan, izpisan v njem, pod gregorijanskim mesecem, njegov mesec z gregorijanskim dnem, izpisanim pod
njim, ali oba meseca drug ob drugem.

## Tabela znakov

`Ctrl+B` ali *Orodja > Tabela znakov* najde znak in ga vtipka tam, kjer je kazalec.

![Okno Tabela znakov: bloki na levi, znaki bloka Basic Latin ter ime in kode izbranega znaka](shots/character-table.svg)

- *Išči* najde znake po imenu, na primer `arrow` ali `euro`.
- Seznam na levi izbere skupino znakov, vrstica pod njim pa zoži skupine po imenu.
- Mreža na desni prikaže skupino. Znak pod kazalcem je opisan na dnu.
- *Vstavi* vtipka znak, *Kopija* pa ga postavi v odložišče.

Na terminalu, nastavljenem na navadne znake ASCII, je tabela *Tabela ASCII* programa DOS Navigator: 256 znakov s
kodo znaka pod kazalcem v desetiškem in šestnajstiškem zapisu.

## SmartPad

`Alt+Q` ali *SmartPad* v meniju `≡` odpre beležnico, ki se ohrani od seje do seje. Ob vsakem odprtju na konec
doda vrstico z datumom in uro ter postavi kazalec pod njo, tako da se beležnica bere kot dnevnik. To je okno
[urejevalnika](editor.md) in se samo shrani, ko ga zaprete.

## Sistemski meni

Meni `≡` na levem koncu menijske vrstice ima to, kar pripada Navigatorju kot celoti.

| Ukaz | Kaj naredi |
|---|---|
| *O programu* | Prikaže različico, licenco in avtorja |
| *Paleta ukazov* | Najde kateri koli [ukaz](windows.md#paleta-ukazov) po nekaj njegovih črkah |
| *Osveži zaslon* | Znova nariše ves zaslon, čez to, kar je nanj pustil drug program |
| *Počitek* | Zdaj zažene ohranjevalnik zaslona |
| *Zajem zaslona*, `Shift+Alt+Ins` | Kopira pravokotnik zaslona v odložišče |
| *Uporabniški zaslon*, `Alt+F5` | Prikaže [konzolo](console.md#konzola), dokler ne pritisnete tipke |
| *Okno izhoda*, `Ctrl+O` | Odloži okna, da lahko tipkate v konzolo, in jih vrne |
| *SmartPad*, `Alt+Q` | Odpre [beležnico](#smartpad) |
| *Koš vklop/izklop* | Prikaže ali skrije koš, na katerega se spuščajo datoteke za brisanje |
| *Igre > Tetris in Pentix*, `Alt+F9` | Odpre [igro](game.md) |

`Alt+X` zapusti Navigator. Prej vpraša; *Ne sprašuj več* v vprašanju ali *Potrditev izhoda* na strani
[Potrditve](settings.md#potrditve) vprašanje izklopi.
