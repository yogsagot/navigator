# Nastavenia

*Možnosti > Nastavenia* obsahuje všetky nastavenia na pätnástich stránkach. `Ctrl+PgUp` a `Ctrl+PgDn` menia stránky; položky v *Možnosti > Konfigurácia* a *Možnosti > Správca súborov* otvoria okno na jeho vlastnej stránke. Keď necháte myš chvíľu na voľbe, zobrazí sa, čo robí.

*OK* zmeny hneď použije a zapíše ich do `navigator.ini`. *Zrušiť* ich zahodí.

![Okno Nastavenia na stránke Potvrdenia, karty stránok sú navrchu](shots/settings.svg)

## Systém

![Okno Nastavenia na stránke Systém: voľby, dočasný adresár, čo robiť pri neočakávanej chybe, hlásenie zamrznutia a prístup root](shots/settings-system.svg)

- *Vnútorný editor* a *Vnútorný prehliadač*: `F4` a `F3` používajú vlastný editor a prehliadač Navigatora. Vypnuté, spustia program z `$EDITOR` a `$PAGER`.
- *Používať systémovú schránku*: kopíruje do schránky pracovného prostredia a vkladá z nej. Vypnuté, Navigator používa vlastnú schránku.
- *Zobraziť skryté súbory*: nový panel zobrazuje skryté súbory. `Ctrl+H` to prepne pre jeden panel.
- *Synchronizovať po kopírovaní*: každý skopírovaný súbor sa zapíše na disk, kým sa považuje za hotový.
- *Vnútorný terminál*: `Ctrl+O` zobrazí konzolu vnútri Navigatora. Vypnuté, odovzdá celý terminál shellu.
- *Okná príkazov zväčšené* a *Okná príkazov modálne*: ako sa otvorí príkaz spustený vo vlastnom okne.
- *Dočasný adresár*: kam idú dočasné súbory. Prázdne znamená `$TMPDIR`.
- *Neočakávané chyby*: neočakávaná chyba buď zobrazí hlásenie s podrobnosťami, alebo ukončí Navigator a vypíše ich.
- *Hlásiť zamrznutie po*: koľko sekúnd sa Navigator smie nereagovať, kým sa dôvod zapíše do `errors.log`.
- *Prístup root*: ako možno krok, ktorému bolo odmietnuté oprávnenie, zopakovať ako root: cez `sudo`, cez `pkexec` alebo nikdy.
- *Držať root otvorený*: koľko minút zostane prístup root otvorený po poslednom použití. Pozri [Práca ako root](as-root.md).

## Spustenie

![Okno Nastavenia na stránke Spustenie: voľby spustenia a ukončenia](shots/settings-startup.svg)

- *Auto spustiť používateľskú ponuku*: používateľská ponuka (`F2`) sa otvorí pri spustení Navigatora.
- *Vymazať históriu*: položky histórie, ktoré nie sú pripnuté, sa pri každom spustení odstránia.
- *Ukončiť po hodine nečinnosti*: Navigator sa ukončí po hodine bez stlačenia klávesu alebo kliknutia.
- *Auto uložiť pracovnú plochu*: okná sa pri ukončení uložia a pri ďalšom spustení vrátia.
- *Zachovať adresár*: aktívny panel si po príkaze a v obnovenej pracovnej ploche ponechá svoj adresár.

## Rozhranie

![Okno Nastavenia na stránke Rozhranie: voľby obrazovky, veľkosť histórie a oneskorenie tipov, jazyk, farby, znaky, značky, smer, karty a lišta okien](shots/settings-interface.svg)

- *Hodiny*, *Skryť ponuku*, *Skryť stavový riadok*: hodiny v lište ponúk, samotná lišta ponúk do stlačenia `F10` a lišta klávesov v spodnom riadku.
- *ESC pre výstup konzoly*: `Esc` na prázdnom príkazovom riadku zobrazí konzolu do ďalšieho stlačenia klávesu.
- *Skryť príkazový riadok* a *Auto skrývať príkazový riadok*: skryjú príkazový riadok vždy alebo kým je prázdny.
- *Blokový kurzor pri vkladaní*: blokový kurzor v príkazovom riadku.
- *Pamätať pozíciu editora* a *Pamätať pozíciu prehliadača*: súbor sa znova otvorí v okne a na mieste, kde ste ho opustili.
- *Sledovať históriu úprav*, *Sledovať históriu zobrazení*, *Sledovať adresáre*: uchovávajú zoznamy, ktoré zobrazujú `Alt+PgUp`, `Alt+PgDn` a `Alt+Backspace`.
- *Dĺžka histórie*: koľko položiek uchováva každý zoznam histórie.
- *Oneskor. tipov (ms)*: ako dlho musí myš zostať na mieste, kým sa zobrazí tip; 0 znamená žiadny.
- *Jazyk*: jazyk popisov a hlásení.
- *Farby*: koľko farieb sa posiela terminálu.
- *Znaky*: aké znaky sa predpokladajú v písme terminálu: obyčajné ASCII, Unicode alebo ikony písma Nerd Font.
- *Stlmiť za dialógmi*: to, čo je za dialógovým oknom, sa vykreslí tlmene.
- *Značky*: ako sa kreslia začiarkavacie políčka a prepínače.
- *Smer textu*: zľava doprava, sprava doľava alebo podľa jazyka.
- *Karty*: kde toto okno zobrazuje svoje karty.
- *Lišta okien*: či sú otvorené okná uvedené v lište ponúk, podľa čísla alebo s názvami.

## Potvrdenia

Každé políčko spôsobí, že sa Navigator pred danou akciou opýta: vymazanie jedného súboru, vymazanie viacerých, vymazanie neprázdneho adresára, vymazanie súborov len na čítanie, vytvorenie adresára, ktorý uvádza kopírovanie, ťahaj-a-pusť, ukončenie, uloženie v editore, odstránenie záložky a zatvorenie okna príkazu, ktorého príkaz ešte beží.

## Šetriče

![Okno Nastavenia na stránke Šetriče: vybrané a dostupné šetriče obrazovky a čas pred spustením](shots/settings-savers.svg)

Šetrič obrazovky prevezme obrazovku po čase bez stlačenia klávesu alebo kliknutia.

- *Vybrané* šetriče sa striedajú. *Pridať* presunie jeden z *Dostupné* a *Odstrániť* ho vyberie.
- *Čas* je, ako dlho čakať, alebo *Nikdy*.
- *Šetrič vyvolať myšou*: presunutie ukazovateľa do pravého horného rohu spustí šetrič okamžite; kým je v pravom dolnom rohu, žiadny sa nespustí.

## Krajina

![Okno Nastavenia na stránke Krajina: formát dátumu, čas, prvý deň týždňa, kalendár a príklad](shots/settings-country.svg)

- *Formát dátumu*: poradie, v akom sa píšu dátumy, alebo *Vlastný* s formátom napísaným na riadku *Vlastný formát*.
- *Čas*: 12-hodinové alebo 24-hodinové hodiny.
- *Týždeň začína*: prvý deň týždňa v kalendároch.
- *Kalendárny systém* a *Zobrazenie*: ktorý kalendár zobrazuje okno Kalendár a či stojí vedľa gregoriánskeho.

*Príklad* zobrazí dátum a čas zapísané podľa vášho výberu.

## Editor/prehliadač

![Okno Nastavenia na stránke Editor/prehliadač: voľby editora, prehliadača, okraje, veľkosť tabulátora, konce riadkov a náhradné kódovanie](shots/settings-editor-viewer.svg)

S čím začína nové okno editora alebo prehliadača. Väčšinu volieb editora možno pre jedno okno prepnúť v jeho ponuke *Možnosti*.

Voľby editora:

- *Vytvárať zálohy*: uloženie klávesom `F2` ponechá starý súbor ako `NAME.bak`.
- *Backspace ruší odsad.*: `Backspace` v úvodných medzerách sa vráti na odsadenie riadka vyššie.
- *Automatické zátvorky*: napísanie `(`, `{` alebo `[` napíše aj jej dvojicu.
- *Auto odsadenie*: `Enter` odsadí nový riadok ako ten nad ním.
- *Auto zalamovanie* a *Zarovnať pri zalamovaní*: riadok napísaný za pravý okraj sa zalomí a zostávajúci riadok sa roztiahne po okraj.
- *Vertikálne bloky*: bloky sa označujú ako stĺpce.
- *Optimálne vyplnenie*: medzery, ktoré dosahujú zarážku tabulátora, sa zapíšu ako tabulátor.
- *Zvýrazniť riadok* a *Zvýrazniť stĺpec*: zvýrazní sa riadok a stĺpec kurzora.
- *Trvalé bloky*: blok zostane označený, keď sa kurzor pohne. *Prepisovať bloky*, pri vypnutom predchádzajúcom: písanie a vkladanie blok nahradí.
- *Zamknúť súbor*: editor drží na svojom súbore zámok, ktorý vidia aj iné programy.
- *Kláves Tab vkladá tab*: `Tab` vkladá znak tabulátora, nie medzery.
- *Čísla riadkov*: riadky sú očíslované vľavo.
- *Jazykový server*: nový editor otvorí svoj text na [jazykovom serveri](editor.md#jazykové-servery), ktorý preň uvádza `lsp.ini`. Predvolene vypnuté, pretože spúšťa program.
- *Lišta možností*: spodný rámec zobrazuje voľby okna a kliknutie jednu prepne.

Voľby prehliadača: *Šestnástkový* otvára súbory v hexadecimálnom zobrazení, *Zalamovať riadky* zalamuje dlhé riadky a *Lišta možností* je ako v editore.

- *Ľavý okraj*, *Pravý okraj*, *Odsek*: okraje pre [formátovanie odsekov](editor.md#okraje).
- *Tabulátor*: šírka tabulátora.
- *Konce riadkov (editor)*: ukončenie riadkov, aké dostane nový súbor.
- *Náhradné kódovanie*: ako editor číta súbor, ktorý nie je v UTF-8.

## Typy náhľadov

![Okno Nastavenia na stránke Typy náhľadov: každý druh súboru, ktorý F3 zobrazuje osobitne, s políčkom na jeho zapnutie a jeho maskami súborov](shots/settings-viewer-types.svg)

Ktoré súbory `F3` zobrazí ako niečo iné než ich text: Markdown, reStructuredText a HTML ako stránku, PDF ako jeho text, obrázky ako obrázky, CSV a TSV ako tabuľku a štruktúrované súbory (JSON, YAML, TOML, XML) ako strom. Každý druh má políčko na zapnutie a riadok [masiek súborov](panels.md#masky-súborov), ktorý určuje, na ktoré súbory sa vzťahuje. *Databázy SQLite* je maska súborov, ktoré sa majú otvoriť ako databáza.

## Panely súborov

![Okno Nastavenia na stránke Panely súborov: správanie a voľby zobrazenia panelov, pravé tlačidlo a zapamätanie nastavení adresára](shots/settings-file-manager.svg)

Správanie:

- *Automaticky meniť adresár*: panel sleduje kurzor v strome vedľa neho.
- *Ťahaj-a-pusť zo stĺpcov*: súbory možno myšou vytiahnuť z panela.
- *Pípnuť po kopírovaní*: po skončení kopírovania zazvoní zvonček terminálu.
- *ENTER otvorí archív*: `Enter` na archíve vojde do neho ako do adresára.
- *ENTER pripojí obrazy diskov*: `Enter` na súbore `.iso` alebo `.img` ho pripojí a otvorí.
- *MEDZERA prepína výber*, *DEL maže súbory*, *BS - do nadradeného adresára*: tieto klávesy pôsobia na panel, kým je príkazový riadok prázdny.
- *Používať klávesy ←/→*: šípky, `Home` a `End` upravujú príkazový riadok, ktorý obsahuje text. Vypnuté, robia to so `Shift`.
- *Automaticky obnovovať panely*: panel znova načíta svoj adresár, keď sa zmení na disku.
- *F8 presúva do koša*: `F8` presunie súbory do koša namiesto ich vymazania.
- *Posielať iné súbory prostrediu*: `Enter` na súbore, pre ktorý nie je nastavený program, ho otvorí v aplikácii pracovného prostredia.
- *Vrátiť na poslednú pozíciu*: pri návrate do adresára sa kurzor dostane tam, kde bol.
- *Šírka stĺpca Miller*: šírka stĺpca v zobrazení Miller.

Zobrazenie:

- *Názvy stĺpcov*: riadok s nadpismi nad stĺpcami.
- *Oddeľovač infa*: čiara nad súčtami pod zoznamom.
- *Znak označenia* a *Znak*: označený súbor je poznačený znakom a toto určuje, ktorým.
- *Riadok cieľa odkazu*: riadok pod panelom ukazuje, kam smeruje symbolický odkaz.
- *Príznaky možností*: spodný rámec zobrazuje voľby panela a kliknutie jednu prepne.
- *Stav Git*: v pracovnom strome gitu stav každého súboru a vetva v názve.

*Pravé tlačidlo* určuje, čo robí pravé tlačidlo myši v paneli: otvorí kontextovú ponuku, alebo označuje súbory. *Zapamätať nastavenia adresára* určuje, ktoré adresáre si ponechávajú vlastné poradie, zobrazenie, stĺpce a masku súborov.

## Info panel

![Okno Nastavenia na stránke Info panel: riadky, ktoré informačný panel zobrazuje, všetky začiarknuté](shots/settings-drive-info.svg)

Ktoré riadky zobrazuje informačný panel (`Ctrl+L`): názov adresára, jeho súčty, súbor pod kurzorom, podrobnosti o médiu, veľkosť zväzku, voľné miesto a menovka, pamäť počítača a informačný súbor adresára.

## Predvoľby panela

![Okno Nastavenia na stránke Predvoľby panela: poradie, riadky pod zoznamom, ľavý panel a režim panela](shots/settings-panel-defaults.svg)

Ako začínajú panely nového správcu súborov.

- *Poradie* a *Opačné poradie*: poradie, v akom sú súbory uvedené.
- *Veľkosť adresára*: veľkosť každého adresára sa spočíta a zobrazí.
- *Aktuálny súbor*, *Vybrané súbory*, *Súčty*, *Voľné miesto*: riadky pod zoznamom.
- *Farby súborov*: súbory sú zafarbené podľa svojho typu.
- *Spustiteľné najprv* a *Archívy najprv*: tieto súbory sú uvedené pred ostatnými.
- *Ľavý panel v novom správcovi bude*: panel súborov, informačný panel, strom alebo nič.
- *Režim panela*: jednoduché, podrobné alebo zoznamové zobrazenie.

## Stĺpce

![Okno Nastavenia na stránke Stĺpce: stĺpce pre disk, pre hľadanie súborov a pre archív](shots/settings-column-defaults.svg)

Ktoré stĺpce panel zobrazuje v podrobnom zobrazení, osobitne pre tri druhy zoznamov. `Alt+K` ich zmení pre jeden panel; pozri [Nastavenie stĺpcov](panels.md#nastavenie-stĺpcov).

- *Disk*: adresár na disku alebo na serveri. Stĺpce sú *Veľkosť*, *Atribúty*, *Odkazy* (koľko mien súbor má), *Vlastník* a *Dátum*.
- *Hľadanie*: zoznam, ktorým [Hľadanie súborov](panels.md#hľadanie-súboru) naplní panel. Rovnaké stĺpce.
- *Archívy*: vnútri archívu. *Pôv. veľkosť*, *Zbalené*, *Pomer* (ako veľmi bol súbor zbalený), *Atribúty*, *Vlastník* a *Dátum*.

## Zvýraznenie

![Okno Nastavenia na stránke Zvýraznenie: masky súborov piatich skupín, ktoré panely zafarbujú](shots/settings-highlight-groups.svg)

[Masky súborov](panels.md#masky-súborov) piatich skupín, ktoré panely zafarbujú: *Obrázky*, *Zvuk a video*, *Dokumenty*, *Zdrojový kód* a *Dočasné súbory*. Súbor, ktorý zodpovedá maske skupiny, je uvedený farbou tejto skupiny, kým je pre panel začiarknuté *Farby súborov*. Samotné farby patria motívu a menia sa v *Možnosti > Farby* ([Farby](customizing.md#farby)).

Tieto skupiny farbia názvy v paneloch; farby textu vnútri súboru v prehliadači a editore sa nastavujú v `highlight.ini` ([Zvýrazňovanie syntaxe](editor.md#zvýraznenie-syntaxe)).

## Komunikácia

![Okno Nastavenia na stránke Komunikácia: časovanie pripojení, stiahnuté súbory, integrácia s pracovným prostredím, voľby ssh a upozornenia](shots/settings-remote.svg)

- *Keep-alive každých*: ako často sa pošle správa, ktorá udržuje pripojenie k serveru otvorené.
- *Pripájanie čaká*: ako dlho čakať, kým server odpovie.
- *Zavrieť nečinné spojenie po*: ako dlho zostane nepoužité spojenie otvorené.
- *Hľadať zmeny každých*: ako často sa adresár na serveri kontroluje na zmeny.
- *Stiahnutý súbor, ktorý program zmenil, ide späť*: či sa taký súbor nahrá znova: po opýtaní, vždy alebo nikdy.
- *Integrácia s prostredím*: služby ktorého pracovného prostredia sa používajú pre zväzky, pripojenia a otváranie súborov.
- *Voľby ssh vzdialeného shellu*: slová pridané k príkazu `ssh` každého vzdialeného shellu.
- *Upozorniť, keď dlhá operácia skončí bez dozoru*: ako sa pracovnému prostrediu oznámi, že dlhá operácia skončila, kým bol terminál na pozadí.

## Nástroje

![Okno Nastavenia na stránke Nástroje: súbory identít age a ako často čítajú zoznam procesov, služby a monitor systému](shots/settings-tools.svg)

- *Súbory identít age*: súbory kľúčov, ktorými `age` dešifruje.
- *Zoznam procesov číta každých*, *Služby čítajú každých*, *Monitor systému číta každých*: ako často sa tieto okná obnovujú.
- *Správca služieb*: s ktorým správcom služieb okno Služby komunikuje.
- *Riadky žurnálu, ktoré F3 ukáže*: koľko záznamu služby `F3` otvorí.
