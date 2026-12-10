# Pomocník Navigatora

Navigator je prepracovanie dvojpanelového správcu súborov DOS Navigator pre moderné terminály. Tieto stránky sú
jeho príručkou: tie isté súbory zobrazuje `F1` priamo v Navigatore.

## Začíname

Obrazovka má hore lištu ponúk, dva [panely](panels.md) so súbormi, pod nimi [príkazový riadok](console.md) a na
spodnom riadku lištu klávesov, ktorá pomenúva, čo funkčné klávesy robia. V termináli, ktorý to hlási, podržanie
`Alt`, `Ctrl` alebo `Shift` ukáže, čo robia s týmto klávesom.

| Kláves | Čo robí |
|---|---|
| `Tab` | Prepína medzi panelmi |
| `Enter` | Vstúpi do adresára alebo otvorí súbor |
| `F3`, `F4` | [Prezrie](viewer.md) alebo [upraví](editor.md) súbor |
| `F5`, `F6` | [Kopíruje, alebo premenuje a presunie](file-operations.md#kopírovanie-a-presun) |
| `F7` | Vytvorí adresár |
| `F8` | Odstráni |
| `F10` | Otvorí ponuku |
| `Ctrl+O` | Zobrazí [konzolu](console.md) za oknami |
| `Alt+X` | Skončí |
| `F1` | Pomoc k tomu, čo robíte; pozrite [Pomoc k pomoci](help.md) |

Každý príkaz je v ponukách s klávesom vedľa neho. `Alt+Shift+P` nájde príkaz podľa napísanej časti jeho názvu.

![Otvorená ponuka Súbor pod lištou ponúk, každý príkaz s klávesom](shots/file-menu.svg)

## Obsah

Súbory a adresáre:

- [Panely](panels.md): pohyb, zobrazenia, zoraďovanie, označovanie, informačný panel, stĺpce, filter,
  hľadanie súborov a duplikátov, súbory zoznamov
- [Operácie so súbormi](file-operations.md): kopírovanie a presun, premenovanie, odstránenie, späť, atribúty,
  odkazy, rozdelenie a spojenie, UU, kontrolné súčty, prevod textu, otvorenie v inej aplikácii,
  tlač
- [Archívy](archives.md): formáty, otvorenie, testovanie, vytvorenie archívu a rozbalenie z neho
- [Porovnávanie](compare.md): adresáre, okno Synchronizovať, dva súbory
- [Stromy adresárov](trees.md): strom vedľa panela, zmena adresára, okno stromu
- [Iné miesta než disk](drives.md): archívy, servery, kontajnery, zväzky, obrazy diskov, kôš
- [Práca ako root](as-root.md): vykonanie toho, na čo nemáte oprávnenie, a prístup root
- [Pripojenia](connections.md): správca pripojení, heslá, kľúče hostiteľov, presmerovania portov, uložené
  pripojenia
- [Záložky](bookmarks.md): zoznam a jeho klávesy

Prezeranie a úprava súborov:

- [Prehliadač](viewer.md): jeho klávesy, otvorenie súboru, stránky, PDF a obrázky, hľadanie, filtrovanie
  riadkov, strom údajov, tabuľky
- [Editor](editor.md): jeho klávesy, otvorenie súboru, bloky, hľadanie a nahradenie, prechod na riadok, okraje,
  zvýrazňovanie syntaxe
- [Makrá](macros.md): zaznamenané klávesy a makrá editora

Práca s Navigatorom:

- [Príkazový riadok a konzola](console.md): spúšťanie príkazov, okná príkazov, histórie
- [Spustenie Navigatora](command-line.md): voľby príkazu `nav`
- [Okná](windows.md): presun medzi oknami, dve zobrazenia jedného textu, operácie na pozadí, uloženie pracovnej
  plochy, zoznam okien, paleta príkazov
- [Dialógové okná](dialogs.md): ich klávesy a výber súboru
- [Kopírovanie a vkladanie](clipboard.md): klávesy, nástroje schránky a to, čo s nimi robí každý terminál
- [Nastavenia](settings.md): každá stránka Možnosti > Nastavenia
- [Klávesy a farby](customizing.md): klávesové skratky, farby motívu
- [Používateľská ponuka a asociácie súborov](user-menu.md)
- [Zásuvné moduly](plugins.md): povolenie, zakázanie, inštalácia a odstránenie, katalóg, `nav plugin`

Nástroje:

- [Kalkulačka](calculator.md): jej štyri podoby, výrazy a klávesy
- [Nástroje](utilities.md): prostredie, informácie o systéme,
  kalendár, tabuľka znakov, SmartPad, systémová ponuka
- [Hra](game.md): jej klávesy, Top 10, jej nastavenie

- [Pomoc k pomoci](help.md): pomoc tam, kde ste, a klávesy tohto okna
