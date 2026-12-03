# Nastavení

*Volby > Nastavení* obsahuje všechna nastavení na patnácti stránkách. Klávesy `Ctrl+PgUp` a `Ctrl+PgDn` přepínají
stránky; položky v *Volby > Konfigurace* a *Volby > Správce souborů* otevírají toto dialogové okno na jeho vlastní
stránce. Když myš spočine na volbě, zobrazí se, co volba dělá.

*OK* změny ihned použije a zapíše je do `navigator.ini`. *Storno* je zahodí.

![Dialogové okno Nastavení na stránce Potvrzení, karty stránek podél horního okraje](shots/settings.svg)

## Systém

![Dialogové okno Nastavení na stránce Systém: volby, adresář dočasných souborů, co dělat při nečekané chybě, hlášení zamrznutí a přístup root](shots/settings-system.svg)

- *Interní editor* a *Interní prohlížeč*: `F4` a `F3` používají vlastní editor a prohlížeč Navigatoru. Když jsou
  vypnuté, spouští se program uvedený v `$EDITOR` a `$PAGER`.
- *Systémová schránka*: kopírování do schránky pracovní plochy a vkládání z ní. Když je vypnutá, Navigator si vede
  vlastní schránku.
- *Zobrazit skryté soubory*: nový panel zobrazuje skryté soubory. `Ctrl+H` to přepne pro jeden panel.
- *Sync po kopírování*: každý zkopírovaný soubor se zapíše až na disk, než se počítá za hotový.
- *Interní terminál*: `Ctrl+O` zobrazí konzoli uvnitř Navigatoru. Když je volba vypnutá, předá celý terminál
  shellu.
- *Okna příkazů zvětšená* a *Okna příkazů modální*: jak se otevře příkaz spuštěný ve vlastním okně.
- *Adresář dočas. souborů*: kam se ukládají dočasné soubory. Prázdná hodnota znamená `$TMPDIR`.
- *Nečekané chyby*: nečekaná chyba buď zobrazí zprávu s podrobnostmi, nebo ukončí Navigator a podrobnosti
  vypíše.
- *Hlásit zamrznutí po*: kolik sekund smí Navigator nereagovat, než se důvod zapíše do `errors.log`.
- *Přístup root*: jak lze krok, kterému bylo odepřeno oprávnění, provést znovu jako root: přes `sudo`, přes
  `pkexec`, nebo nikdy.
- *Držet root otevřený*: kolik minut zůstane přístup root otevřený po posledním použití. Viz
  [Práce jako root](as-root.md).

## Spuštění

![Dialogové okno Nastavení na stránce Spuštění: volby pro spuštění a ukončení](shots/settings-startup.svg)

- *Spustit uživatelské menu*: při spuštění Navigatoru se otevře uživatelská nabídka (`F2`).
- *Vymazat historii*: položky historie, které nejsou připnuté, se při každém spuštění odstraní.
- *Konec po hodině nečinnosti*: Navigator se ukončí po hodině bez stisku klávesy či kliknutí.
- *Automaticky uložit plochu*: okna se při ukončení uloží a při dalším spuštění se vrátí.
- *Zachovat adresář*: aktivní panel si ponechá svůj adresář po příkazu i v obnovené ploše.

## Rozhraní

![Dialogové okno Nastavení na stránce Rozhraní: volby obrazovky, délka historie a prodleva tipu, jazyk, barvy, glyfy, značky, směr, karty a pruh oken](shots/settings-interface.svg)

- *Hodiny*, *Skrýt menu*, *Skrýt stavový řádek*: hodiny na liště nabídek, samotná lišta nabídek až do stisku
  `F10` a řádek kláves na spodním řádku.
- *ESC pro uživatelskou obr.*: `Esc` na prázdném příkazovém řádku zobrazí konzoli až do další klávesy.
- *Skrýt příkazový řádek* a *Automaticky skrýt přík. řádek*: skrýt příkazový řádek vždy, nebo jen když je
  prázdný.
- *Blokový kurzor*: blokový kurzor na příkazovém řádku.
- *Pamatovat pozici editoru* a *Pamatovat pozici prohlížeče*: soubor se znovu otevře v okně a na místě, kde byl
  opuštěn.
- *Historie úprav souborů*, *Historie prohlížení*, *Historie adresářů*: vést seznamy, které zobrazují
  `Alt+PgUp`, `Alt+PgDn` a `Alt+Backspace`.
- *Délka historie*: kolik položek si každý seznam historie ponechá.
- *Prodleva tipu (ms)*: jak dlouho musí myš spočinout, než se zobrazí tip; 0 znamená žádný tip.
- *Jazyk*: jazyk popisků a zpráv.
- *Barvy*: kolik barev se posílá terminálu.
- *Glyfy*: které znaky má podle předpokladu písmo terminálu: prosté ASCII, Unicode, nebo ikony Nerd Fontu.
- *Ztlumit pozadí dialogů*: to, co je za dialogovým oknem, se vykreslí bledě.
- *Značky*: jak se kreslí zaškrtávací pole a přepínače.
- *Směr textu*: zleva doprava, zprava doleva, nebo podle toho, jak se čte jazyk.
- *Karty nastavení*: kde toto dialogové okno zobrazuje své karty.
- *Pruh oken*: zda se otevřená okna vypisují na liště nabídek, a to číslem, nebo s názvy.

## Potvrzení

Každé zaškrtávací pole způsobí, že se Navigator před danou akcí zeptá: mazání jednoho souboru, mazání několika
souborů, mazání neprázdného adresáře, mazání souborů jen pro čtení, vytvoření adresáře, který kopírování uvádí,
táhni a pusť, ukončení, uložení v editoru, smazání záložky a zavření okna příkazu, jehož příkaz stále běží.

## Spořiče

![Dialogové okno Nastavení na stránce Spořiče: vybrané a dostupné spořiče obrazovky a doba, než se některý spustí](shots/settings-savers.svg)

Spořič obrazovky převezme obrazovku po určité době bez stisku klávesy či kliknutí.

- *Vybrané spořiče* se střídají. *Přidat* přesune spořič z *Dostupné spořiče* a *Odebrat* jej vyjme.
- *Čas* je doba čekání, nebo *Nikdy*.
- *Spořič vyvolat myší*: přesunutí ukazatele do pravého horního rohu spořič ihned spustí; dokud je ukazatel
  v pravém dolním rohu, žádný se nespustí.

## Země

![Dialogové okno Nastavení na stránce Země: formát data, čas, první den týdne, kalendář a příklad](shots/settings-country.svg)

- *Formát data*: pořadí, v jakém se data zapisují, nebo *Vlastní* s formátem vypsaným na řádku
  *Vlastní formát*.
- *Čas*: 12hodinový nebo 24hodinový formát.
- *Týden začíná*: první den týdne v kalendářích.
- *Typ kalendáře* a *Zobraz. kalendáře*: který kalendář zobrazuje okno Kalendář a zda stojí vedle
  gregoriánského.

*Příklad* ukazuje datum a čas zapsané podle zvolených voleb.

## Editor/prohlížeč

![Dialogové okno Nastavení na stránce Editor/prohlížeč: volby editoru, volby prohlížeče, okraje, šířka tabulátoru, konec řádku a náhradní kódování](shots/settings-editor-viewer.svg)

S čím začíná nové okno editoru nebo prohlížeče. Většinu voleb editoru lze pro jedno okno přepnout v jeho
nabídce *Volby*.

Volby editoru:

- *Vytvářet zálohy*: uložení klávesou `F2` ponechá starý soubor jako `NAME.bak`.
- *Backspace ruší odsazení*: `Backspace` v úvodních mezerách se vrátí na odsazení některého řádku výše.
- *Autozávorky*: napsání `(`, `{` nebo `[` napíše i párovou závorku.
- *Autoodsazení*: `Enter` odsadí nový řádek stejně jako řádek nad ním.
- *Automatické zalamování* a *Zarovnat při zalomení*: řádek napsaný za pravý okraj se zalomí a řádek, který
  zůstane, se roztáhne k okraji.
- *Svislé bloky*: bloky se označují jako sloupce.
- *Optimální výplň*: mezery, které sahají k zarážce tabulátoru, se zapíší jako tabulátor.
- *Zvýraznit řádek* a *Zvýraznit sloupec*: řádek a sloupec kurzoru jsou zvýrazněné.
- *Bloky trvalé*: blok zůstane označený, i když se kurzor pohne. *Přepisovat bloky*, když je tato volba vypnutá:
  psaní a vkládání nahradí blok.
- *Zamknout soubor*: editor drží na svém souboru zámek, který ostatní programy vidí.
- *Tab vkládá tabulátory*: `Tab` vloží znak tabulátoru, ne mezery.
- *Čísla řádků*: řádky jsou očíslované podél levého okraje.
- *Jazykový server*: nový editor otevře svůj text na [jazykovém serveru](editor.md#jazykové-servery), který pro
  něj uvádí `lsp.ini`. Ve výchozím stavu vypnuto, protože spouští program.
- *Pruh možností*: spodní rámeček zobrazuje volby okna a kliknutím se volba přepne.

Volby prohlížeče: *Hex režim* otevírá soubory v šestnáctkovém zobrazení, *Lámání řádků* zalamuje dlouhé řádky
a *Pruh možností* funguje jako u editoru.

- *Levý okraj*, *Pravý okraj*, *Odstavec*: okraje pro [formátování odstavců](editor.md#okraje).
- *Šířka tabulátoru*: šířka tabulátoru.
- *Konec řádku (editor)*: konec řádku, který dostane nový soubor.
- *Náhradní kódování*: jak editor čte soubor, který není v UTF-8.

## Typy prohlížeče

![Dialogové okno Nastavení na stránce Typy prohlížeče: každý druh souboru, který F3 zobrazuje zvláštním způsobem, se zaškrtávacím polem k zapnutí a maskami souborů](shots/settings-viewer-types.svg)

Které soubory `F3` zobrazuje jinak než jako jejich text: Markdown, reStructuredText a HTML jako stránku, PDF jako
jeho text, obrázky jako obrázky, CSV a TSV jako tabulku a strukturované soubory (JSON, YAML, TOML, XML) jako
strom. Každý typ má zaškrtávací pole, kterým se zapíná, a řádek [masek souborů](panels.md#masky-souborů), který
říká, na které soubory se vztahuje. *Databáze SQLite* je maska souborů, které se otevírají jako databáze.

## Souborové panely

![Dialogové okno Nastavení na stránce Souborové panely: chování a volby zobrazení panelů, pravé tlačítko a pamatování nastavení adresářů](shots/settings-file-manager.svg)

Chování:

- *Automatická změna adresáře*: panel sleduje kurzor ve stromu vedle sebe.
- *Táhni-a-pusť ze sloupců*: soubory lze z panelu vytáhnout myší.
- *Pípnout po kopírování*: po skončení kopírování zazvoní zvonek terminálu.
- *ENTER otevře archiv*: `Enter` na archivu do něj vstoupí jako do adresáře.
- *ENTER připojí obrazy disků*: `Enter` na souboru `.iso` nebo `.img` jej připojí a otevře.
- *MEZERNÍK přepíná označení*, *DEL maže soubory*, *BS - do nadřazeného adr.*: tyto klávesy působí na panel,
  dokud je příkazový řádek prázdný.
- *Klávesy ←/→*: šipky, `Home` a `End` upravují příkazový řádek, na kterém je text. Když je volba vypnutá, dělají
  to se `Shift`.
- *Autoobnova panelů*: panel znovu načte svůj adresář, když se změní na disku.
- *F8 přesouvá do Koše*: `F8` přesouvá soubory do Koše, místo aby je mazal.
- *Předat ostatní soubory desktopu*: `Enter` na souboru, pro který není nastaven žádný program, jej otevře v aplikaci
  pracovní plochy.
- *Vrátit kurzor na poslední místo*: po návratu do adresáře je kurzor tam, kde zůstal.
- *Šířka Millerova sloupce*: šířka sloupce v Millerově zobrazení.

Zobrazení:

- *Záhlaví sloupců*: řádek s nadpisy nad sloupci.
- *Oddělovač informací*: čára nad součty pod výpisem.
- *Znak označení* a *Znak*: označený soubor se vyznačí znakem, a kterým.
- *Řádek cíle odkazu*: řádek pod panelem ukazuje, kam vede symbolický odkaz.
- *Příznaky voleb*: spodní rámeček zobrazuje volby panelu a kliknutím se volba přepne.
- *Stav gitu*: v pracovním stromu gitu stav každého souboru a větev v titulku.

*Pravé tlačítko* určuje, co v panelu dělá pravé tlačítko myši: otevře místní nabídku, nebo označuje soubory.
*Pamatovat nastavení adresáře* určuje, které adresáře si ponechají vlastní řazení, zobrazení, sloupce a masku
souborů.

## Info panel

![Dialogové okno Nastavení na stránce Info panel: řádky, které zobrazuje informační panel, všechny zaškrtnuté](shots/settings-drive-info.svg)

Které řádky zobrazuje informační panel (`Ctrl+L`): název adresáře, jeho součty, soubor pod kurzorem, údaje
o médiu, velikost svazku, volné místo a jmenovku, paměť počítače a informační soubor adresáře.

## Výchozí panely

![Dialogové okno Nastavení na stránce Výchozí panely: řazení, řádky pod výpisem, levý panel a režim panelu](shots/settings-panel-defaults.svg)

Jak začínají panely nového správce souborů.

- *Řadit podle* a *Obrácené pořadí*: pořadí, v jakém se soubory vypisují.
- *Velikost adresářů*: velikost každého adresáře se spočítá a zobrazí.
- *Aktuální soubor*, *Vybrané soubory*, *Celkem*, *Volné místo*: řádky pod výpisem.
- *Zvýraznění souborů*: soubory se barví podle svého typu.
- *Spustitelné první* a *Archivy první*: tyto soubory se vypisují před ostatními.
- *Levý panel v novém Správci bude*: souborový panel, informační panel, strom, nebo nic.
- *Režim panelu*: jednoduché, podrobné nebo seznamové zobrazení.

## Sloupce

![Dialogové okno Nastavení na stránce Sloupce: sloupce pro disk, pro hledání souborů a pro archiv](shots/settings-column-defaults.svg)

Které sloupce panel zobrazuje v podrobném zobrazení, nastavené zvlášť pro tři druhy výpisu. `Alt+K` je změní
pro jeden panel; viz [Nastavení sloupců](panels.md#nastavení-sloupců).

- *Disk*: adresář na disku nebo na serveru. Sloupce jsou *Velik.*, *Atributy*, *Odkazy* (kolik jmen soubor
  má), *Vlastník* a *Datum*.
- *Hledání*: výpis, kterým [Hledat soubor](panels.md#hledání-souborů) naplní panel. Tytéž sloupce.
- *Archivy*: uvnitř archivu. *Původní velikost*, *Kompr. velikost*, *Poměr* (jak moc byl soubor
  zkomprimován), *Atributy*, *Vlastník* a *Datum*.

## Zvýraznění

![Dialogové okno Nastavení na stránce Zvýraznění: masky souborů pěti skupin, které panely barví](shots/settings-highlight-groups.svg)

[Masky souborů](panels.md#masky-souborů) pěti skupin, které panely barví: *Obrázky*, *Audio a video*,
*Dokumenty*, *Zdrojový kód* a *Dočasné soubory*. Soubor, který odpovídá masce skupiny, se vypíše barvou této
skupiny, pokud je pro panel zaškrtnuto *Zvýraznění souborů*. Samotné barvy patří motivu a mění se v
*Volby > Barvy* ([Barvy](customizing.md#barvy)).

Tyto skupiny barví názvy v panelech; jaké barvy dostane text uvnitř souboru v prohlížeči a editoru, se nastavuje
v `highlight.ini` ([Zvýrazňování syntaxe](editor.md#zvýraznění-syntaxe)).

## Komunikace

![Dialogové okno Nastavení na stránce Komunikace: časování spojení, stažené soubory, integrace s pracovní plochou, volby ssh a oznámení](shots/settings-remote.svg)

- *Udržovat spojení každých*: jak často se posílá zpráva, která udržuje spojení se serverem otevřené.
- *Čekání na připojení*: jak dlouho se čeká na odpověď serveru.
- *Ukončit nečinné spojení po*: jak dlouho zůstane nepoužívané spojení otevřené.
- *Hledat změny každých*: jak často se kontroluje, zda se adresář na serveru změnil.
- *Stažený soubor změněný programem se vrátí*: zda se takový soubor znovu nahraje: po dotazu, vždy, nebo nikdy.
- *Integrace s desktopem*: služby které pracovní plochy se používají pro svazky, spojení a otevírání souborů.
- *Volby ssh pro vzdálený shell*: slova přidaná k příkazu `ssh` každého vzdáleného shellu.
- *Oznámit, když dlouhá operace skončí bez dozoru*: jak se pracovní plocha dozví, že dlouhá operace skončila,
  zatímco byl terminál v pozadí.

## Nástroje

![Dialogové okno Nastavení na stránce Nástroje: soubory identit age a jak často načítají seznam procesů, služby a monitor systému](shots/settings-tools.svg)

- *Soubory identit age*: soubory klíčů, kterými `age` dešifruje.
- *Procesy: načítat každých*, *Služby: načítat každých*, *Monitor systému: každých*: jak často se tato okna
  obnovují.
- *Správce služeb*: se kterým správcem služeb komunikuje okno Služby.
- *Řádků žurnálu pro F3*: kolik záznamů protokolu služby `F3` zobrazí při otevření.
