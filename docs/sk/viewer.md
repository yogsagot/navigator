# Prehliadač

`F3` zobrazí súbor pod kurzorom bez toho, aby ho zmenil. Otvorí sa okamžite, nech je súbor akokoľvek veľký.

![Prehliadač so súborom Pythonu, jeho text je farebný, poloha v súbore je na dolnom ráme](shots/viewer.svg)

## Klávesy

| Kláves | Čo robí |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Posúva |
| `F2` | Zalamuje dlhé riadky, alebo zalamovanie vypne |
| `F4` | Prepína medzi textom, hexom a výpisom |
| `F5` | Prejde na adresu |
| `F6` | Zmení filter znakov |
| `F7` | Hľadá; `Shift+F7` hľadá znova, `Ctrl+F7` dozadu |
| `Shift+F3` | Zobrazí súbor Markdown, HTML a podobný vykreslený, alebo ako zdrojový text |
| `Shift+F4` | Upraví súbor |
| `Shift+F5` | Uloží súbor pod iným názvom |
| `Shift+F6` | Vyberie kódovanie, v ktorom sa text číta |
| `Ctrl+T` | Sleduje koniec súboru, ktorý rastie |
| `Ctrl+G` | Zobrazí iba riadky, ktoré zodpovedajú textu |
| `Alt+PgDn` | Zobrazí zoznam predtým prezeraných súborov |
| `Esc`, `F3` | Zavrie prehliadač |

![Ten istý súbor v režime hex: posun, bajty a znaky, ktoré predstavujú](shots/viewer-hex.svg)

Rovnaké príkazy sú v ponuke *Zobraziť*, ktorá je na lište ponúk, kým je prehliadač otvorený.

V režime hex môžete meniť bajty: napíšte hexadecimálne číslice priamo na ne, alebo stlačte `Tab` a píšte znaky.
`Shift+F2` zapíše zmeny do súboru.

## Otvorenie súboru

| Kláves alebo položka | Čo robí |
|---|---|
| `F3`, *Súbor > Zobraziť > Tak ako je* | Zobrazí súbor pod kurzorom tak, ako sa jeho druh zobrazuje najlepšie, pozri nižšie |
| `Alt+F3`, *Súbor > Zobraziť > Iný prehliadač* | Zobrazí ho vo vlastnom prehliadači Navigatora, nikdy ako tabuľku, archív ani programom z `viewers.ini` |
| *Súbor > Zobraziť > Ako text*, *Ako hex* | Otvorí prehliadač v režime text alebo hex |
| *Súbor > Zobraziť > Ako databázu* | Otvorí súbor dBase alebo SQLite ako [tabuľku](#tabuľky), nech sa volá akokoľvek |
| *Súbor > Zobraziť > Ako tabuľkový hárok* | Otvorí súbor CSV alebo TSV ako tabuľku |
| *Súbor > Zobraziť > Otvoriť* | Zobrazí súbor, ktorý vyberiete v [dialógovom okne súborov](dialogs.md#výber-súboru), bez potreby správcu súborov |
| `Alt+PgDn` | Zobrazí súbor zo zoznamu predtým prezeraných súborov |

`F3` otvorí súbor dBase, SQLite alebo CSV ako tabuľku a archív otvorí tak, ako to robí `Enter`. Inak, ak
`viewers.ini` určuje pre súbor program, zobrazí ho tento program ([asociácie súborov](user-menu.md#asociácie-súborov));
v opačnom prípade ho zobrazí prehliadač Navigatora. Ak je na stránke [System](settings.md#systém) nastavení
vypnuté *Internal viewer*, `F3` spustí program z `viewers.ini`, inak `$PAGER`.

`F3` na adresári spočíta veľkosť všetkého v ňom.

## Čo zobrazuje osobitne

Niektoré súbory sa zobrazia ako niečo iné než ich text. `Shift+F3` alebo *Zobraziť > Vykreslené zobrazenie* prepína
medzi tým a vlastným textom súboru; značka na dolnom ráme, napríklad `{Markdown}`, je preškrtnutá, kým vidíte
text, a kliknutie na ňu prepína tiež.

![Súbor Markdown zobrazený ako stránka: podčiarknutý nadpis, odsek, zoznam s odrážkami a tabuľka, a {Markdown} na dolnom ráme](shots/markup-view.svg)

- **Markdown a HTML** sa zobrazia ako stránka: nadpisy, zoznamy, tabuľky, citácie a bloky kódu
  sú rozložené a odseky zalomené na šírku okna. Váš terminál môže otvoriť odkaz na stránke.
  Hľadanie klávesom `F7` prehľadáva text samotného súboru a ukáže miesto na stránke.
- So [zásuvným modulom](plugins.md) *documents* sa ako stránka zobrazia aj **súbory reStructuredText, EPUB, Word a OpenDocument** a
  **PDF** ako jeho text, strana po strane: obrázky v ňom sa vynechajú a `F7` nenájde text PDF, pretože je zabalený
  vnútri súboru.
- **Grafika ANSI** (`.ans`) sa vykreslí vo vlastných farbách, ako ju kreslila obrazovka DOSu alebo BBS: jej bloky a
  čiary z kódovej stránky 437, jej šestnásť farieb VGA a jej pohyby kurzora. `Shift+F3` namiesto toho ukáže jej
  riadiace kódy.
- **Obrázok** sa nakreslí ako obrázok na termináli, ktorý to dokáže, cez grafický protokol kitty alebo
  sixel. Väčšina druhov obrázkov vyžaduje balík Pythonu Pillow (`pip install navigator-fm[images]`);
  bez neho sa nakreslí iba PNG na kitty. Inde sa zobrazia bajty obrázka. `--graphics` na
  [príkazovom riadku](command-line.md#farby-a-znaky) určí, čo terminál dokáže, keď sa jeho opýtanie nepodarí.
- **JSON, YAML, TOML, XML a zoznamy vlastností** sa otvoria ako text a `Shift+F3` ich zobrazí ako [strom
  dát](#strom-dát).
- **Súbory dBase, SQLite a CSV** sa otvoria ako [tabuľka](#tabuľky) záznamov vo vlastnom okne.

Súbor väčší ako 4 MB, alebo obrázok väčší ako 64 MB, sa zobrazí ako text. Nastavenia
[Typy náhľadov](settings.md#typy-náhľadov) určujú, ktoré druhy sa zobrazujú osobitne a podľa akých masiek súborov.

## Rýchly náhľad

`Ctrl+Q` zobrazí súbor pod kurzorom na mieste druhého panela a sleduje kurzor pri jeho pohybe. `Tab`
presunie klávesnicu do náhľadu, kde fungujú klávesy prehliadača.

![Rýchly náhľad na mieste pravého panela: text súboru LICENSE pod kurzorom ľavého panela](shots/quick-view.svg)

## Hľadanie

`F7` hľadá v súbore. `Shift+F7` hľadá znova a `Ctrl+F7` hľadá dozadu.

![Okno hľadania v prehliadači: text, ten istý text ako hex bajty, voľby a smer](shots/viewer-find.svg)

- *Hľadať* je text, ktorý sa hľadá. *Hex* je rovnaké hľadanie zapísané ako bajty v hexadecimálnych číslicach;
  píšte do toho riadka, ktorý sa hodí k tomu, čo hľadáte.
- *Rozlišovať veľkosť* rozlišuje veľké písmená od malých.
- *Celé slová* preskočí text, kde je súčasťou dlhšieho slova.
- *Smer*: *Dopredu* smerom ku koncu súboru, alebo *Dozadu* smerom k jeho začiatku.

Hľadanie vo veľkom súbore zobrazuje svoj priebeh a ukončí ho *Stop*, `Esc` alebo `Enter`.

## Prejsť na adresu

`F5` v režime hex sa opýta na *Adresu*, polohu v súbore zapísanú hexadecimálne, a zobrazí súbor od nej.

## Filtrovanie riadkov

`Ctrl+G` alebo *Zobraziť > Filtrovať riadky* zobrazí iba riadky, ktoré obsahujú text.

![Okno Filtrovať riadky: text error a voľby Regulárny výraz, Rozlišovať veľkosť a Invertovať](shots/filter-lines.svg)

- *Regulárny výraz* chápe text ako regulárny výraz.
- *Rozlišovať veľkosť* rozlišuje veľké písmená od malých.
- *Invertovať (nezodpovedajúce riadky)* zobrazí riadky, ktoré ho neobsahujú.

## Strom dát

`Shift+F3` na súbore JSON, YAML, TOML, XML alebo na zozname vlastností zobrazí jeho dáta ako strom a ďalšie
`Shift+F3` sa vráti k textu. Riadok dole je cesta uzla pod kurzorom.

![Strom dát súboru JSON: jeho kľúče a hodnoty, vetvy panels a servers sú otvorené a .panels, cesta uzla pod kurzorom, je dole](shots/data-tree.svg)

| Kláves | Čo robí |
|---|---|
| `F7` | Hľadá v kľúčoch a hodnotách; `Shift+F7` hľadá znova |
| `Ctrl+S` | Nájde kľúč počas písania |
| `Ctrl+Ins` | Skopíruje cestu uzla do schránky |
| `Ctrl+Shift+C` | Skopíruje hodnotu uzla do schránky |
| `Shift+F4` | Upraví súbor |
| `Esc` | Zavrie okno |

Ponuka *Dáta* má rovnaké príkazy a *Rozbaliť všetko*.

## Hľadanie v tabuľke

`F7` v tabuľke hľadá text v záznamoch. `Shift+F7` hľadanie zopakuje.

- *Hľadaný text* je text, ktorý sa hľadá.
- *Rozlišovať veľkosť* rozlišuje veľké písmená od malých.
- *Rozsah*: *V poli kurzora* hľadá iba v stĺpci, v ktorom je kurzor, *Vo všetkých poliach* v každom stĺpci.
- *Smer*: *Dopredu* od kurzora k poslednému záznamu, *Dozadu* k prvému, alebo *Celý rozsah*
  od prvého záznamu.

## Tabuľky

Súbor dBase, SQLite alebo CSV sa otvorí ako tabuľka záznamov.

![Súbor CSV ako tabuľka: riadok hlavičky s piatimi stĺpcami a osem záznamov, a 1/8 na dolnom ráme](shots/table-view.svg)

- `F2` zobrazí štruktúru tabuľky: jej polia a ich typy.
- `F3` na poli memo zobrazí text memo v okne, kde fungujú klávesy prehliadača.
- `F6` na súbore SQLite sa opýta na dopyt. Spustí sa iba dopyt, ktorý číta; súbor sa nikdy nezmení.
- `Shift+F6` na súbore CSV alebo TSV nastaví, ako sa člení na bunky: *Oddeľovač* (*Čiarka*, *Bodkočiarka*, *Tab*,
  *Rúra*, alebo *Ostatné* so znakom napísaným vedľa), či je *Prvý riadok je hlavička* a
  *Kódovanie*.
