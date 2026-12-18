# Štítky

Zásuvný modul štítků vám umožní opatřit soubory a adresáře vlastními slovy („práce“, „faktury“, „přečíst“) a podle
štítku je znovu najít. Štítky jsou tytéž, jaké používá Dolphin z KDE: ukládají se u každého souboru v jeho rozšířeném
atributu `user.xdg.tags`, takže štítek přidělený v Navigatoru se ukáže v Dolphinu a naopak, a putují se souborem, když
se kopíruje nebo přesouvá na stejný druh disku.

## Zobrazení štítků

- Za oštítkovaným názvem je v panelech `•`.
- Okno *Nastavení sloupců* (`Alt+K`) má pro podrobné zobrazení sloupec *Štítky*, zpočátku vypnutý, který vypisuje
  štítky každého souboru.
- `Alt+B` (pořadí řazení) má *podle štítků*: oštítkované soubory napřed, seskupené podle svých štítků, neoštítkované
  nakonec.

## Štítkování

Vyberte soubory (nebo na jeden nastavte kurzor) a zvolte `Nástroje > Zásuvné moduly > Štítky > Oštítkovat...`, nebo
*Štítky...* v místní nabídce panelu (pravé tlačítko myši, pod *Zásuvné moduly*). Okno ukáže štítky, které mají všechny
ty soubory společné, oddělené čárkami. Upravte je a stiskněte `Enter`:

- štítek, který přidáte, se přidá každému vybranému souboru;
- štítek, který odeberete, se odebere každému vybranému souboru;
- ostatní štítky každého souboru zůstanou beze změny.

Vymazáním řádku se společné štítky odeberou. Štítek nesmí obsahovat čárku.

Štítky se zapisují stejně jako atributy souborů (`Alt+E`), takže zásuvný modul, který hlídá vaše soubory, to může
odmítnout, a kde vám chybí oprávnění, nabídne se *Jako root*. `Soubor > Zpět` (`Ctrl+Z`) vrátí štítky do původního
stavu.

## Hledání podle štítku

`Nástroje > Zásuvné moduly > Štítky > Hledat podle štítku...` se zeptá na štítek a vypíše každý soubor a adresář pod
adresářem panelu, který ho má, bez ohledu na velikost písmen (`Red` najde `red`). Seznam je výpis hledání: pracujte se
soubory jako v kterémkoli panelu a `..` vás vrátí zpět.

## Kde štítky fungují

Jen u souborů na disku tohoto počítače, a jen tam, kde souborový systém ukládá rozšířené atributy. Obvyklé souborové
systémy Linuxu to dělají (ext4, Btrfs, XFS a tmpfs na novějších jádrech); jednotky FAT a exFAT ne a některá síťová
sdílení také ne. Soubor tam prostě žádné štítky nemá. Archivy a vzdálené panely je nemají také.
