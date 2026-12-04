# Nastavitve

*Možnosti > Nastavitve* vsebuje vse nastavitve na petnajstih straneh. `Ctrl+PgUp` in `Ctrl+PgDn` menjata strani; ukazi v *Možnosti > Konfiguracija* in *Možnosti > Upravitelj datotek* odprejo okno na svoji strani. Če miško pustite nad možnostjo, se pokaže, kaj naredi.

*OK* spremembe uveljavi takoj in jih zapiše v `navigator.ini`. *Prekliči* jih zavrže.

![Okno Nastavitve na strani Potrditve, zavihki strani so na vrhu](shots/settings.svg)

## Sistem

![Okno Nastavitve na strani Sistem: možnosti, začasna mapa, ravnanje ob nepričakovani napaki, poročilo o zastoju in dostop root](shots/settings-system.svg)

- *Notranji urejevalnik* in *Notranji pregledovalnik*: `F4` in `F3` uporabita Navigatorjev urejevalnik in pregledovalnik. Če sta izklopljena, zaženeta program, imenovan v `$EDITOR` in `$PAGER`.
- *Uporabi sistemsko odložišče*: kopira v odložišče namizja in prilepi iz njega. Če je izklopljeno, ima Navigator svoje odložišče.
- *Pokaži skrite datoteke*: nova plošča pokaže skrite datoteke. `Ctrl+H` preklopi eno ploščo.
- *Sync po kopiranju*: vsaka kopirana datoteka se zapiše na disk, preden se šteje za dokončano.
- *Notranji terminal*: `Ctrl+O` pokaže konzolo v Navigatorju. Če je izklopljeno, preda celoten terminal lupini.
- *Okna ukazov povečana* in *Okna ukazov modalna*: kako se odpre ukaz, zagnan v svojem oknu.
- *Začasna mapa*: kam gredo začasne datoteke. Prazno pomeni `$TMPDIR`.
- *Nepričakovane napake*: nepričakovana napaka bodisi pokaže sporočilo s podrobnostmi bodisi zapre Navigator in jih izpiše.
- *Javi zastoj po*: koliko sekund se Navigator sme ne odzivati, preden se vzrok zapiše v `errors.log`.
- *Dostop root*: kako je mogoče korak, ki mu je bilo dovoljenje zavrnjeno, ponoviti kot root: prek `sudo`, prek `pkexec` ali nikoli.
- *Drži root odprt*: koliko minut ostane dostop root odprt po zadnji uporabi. Glejte [Delo kot root](as-root.md).

## Zagon

![Okno Nastavitve na strani Zagon: možnosti ob zagonu in izhodu](shots/settings-startup.svg)

- *Samodejno zaženi uporabniški meni*: uporabniški meni (`F2`) se odpre ob zagonu Navigatorja.
- *Počisti zgodovino*: vnosi zgodovine, ki niso pripeti, se ob vsakem zagonu odstranijo.
- *Izhod po uri nedejavnosti*: Navigator se zapre po eni uri brez pritiska tipke ali klika.
- *Samodejno shrani namizje*: okna se shranijo ob izhodu in ob naslednjem zagonu povrnejo.
- *Ohrani mapo*: aktivna plošča po ukazu in v obnovljenem namizju obdrži svojo mapo.

## Vmesnik

![Okno Nastavitve na strani Vmesnik: možnosti zaslona, velikost zgodovine in zakasnitev namigov ter jezik, barve, znaki, oznake, smer, zavihki in vrstica oken](shots/settings-interface.svg)

- *Ura*, *Skrij menijsko vrstico*, *Skrij vrstico stanja*: ura v menijski vrstici, sama menijska vrstica do `F10` in vrstica tipk v spodnji vrstici.
- *ESC za uporabniški zaslon*: `Esc` v prazni ukazni vrstici pokaže konzolo do naslednje tipke.
- *Skrij ukazno vrstico* in *Samodejno skrij ukazno vrstico*: ukazno vrstico skrije vedno ali dokler je prazna.
- *Bločna kazalka pri vstavljanju*: bločna kazalka v ukazni vrstici.
- *Položaj urejevalnika* in *Položaj pregledovalnika*: datoteka se ponovno odpre v oknu in na mestu, kjer je bila zapuščena.
- *Sledi zgodovini urejanja*, *Sledi zgodovini ogledov*, *Sledi mapam*: vodijo sezname, ki jih pokažejo `Alt+PgUp`, `Alt+PgDn` in `Alt+Backspace`.
- *Zgodovina*: koliko vnosov hrani vsak seznam zgodovine.
- *Namigi (ms)*: kako dolgo miška miruje, preden se pokaže namig; 0 pomeni brez namigov.
- *Jezik*: jezik napisov in sporočil.
- *Barve*: koliko barv se pošlje terminalu.
- *Znaki*: kateri znaki naj bi bili v pisavi terminala: navaden ASCII, Unicode ali ikone pisave Nerd Font.
- *Zatemni za pogovori*: vse za pogovornim oknom je narisano bledo.
- *Oznake*: kako so narisana potrditvena polja in izbirni gumbi.
- *Smer besedila*: od leve proti desni, od desne proti levi ali tako, kot bere jezik.
- *Zavihki*: kje to okno pokaže svoje zavihke.
- *Vrstica oken*: ali so odprta okna navedena v menijski vrstici, po številki ali z naslovi.

## Potrditve

Vsako polje naredi, da Navigator vpraša pred dejanjem: brisanjem ene datoteke, brisanjem več datotek, brisanjem mape, ki ni prazna, brisanjem datotek samo za branje, ustvarjanjem mape, ki jo imenuje kopiranje, povleci-in-spusti, izhodom, shranjevanjem v urejevalniku, brisanjem zaznamka in zapiranjem okna ukaza, katerega ukaz se še izvaja.

## Ohranjevalniki

![Okno Nastavitve na strani Ohranjevalniki: izbrani in razpoložljivi ohranjevalniki zaslona ter čas do zagona](shots/settings-savers.svg)

Ohranjevalnik zaslona prevzame zaslon po določenem času brez pritiska tipke ali klika.

- *Izbrani* ohranjevalniki se izmenjujejo. *Dodaj* prestavi enega iz seznama *Razpoložljivi*, *Odstrani* pa ga vzame ven.
- *Čas* je, kako dolgo se čaka, ali *Nikoli*.
- *Ohranjevalnik kliči z miško*: premik kazalca v zgornji desni kot takoj zažene ohranjevalnik; dokler je v spodnjem desnem kotu, se noben ne zažene.

## Država

![Okno Nastavitve na strani Država: oblika datuma, čas, prvi dan v tednu, koledar in primer](shots/settings-country.svg)

- *Oblika datuma*: vrstni red, v katerem so zapisani datumi, ali *Lastna* z oblikovnim nizom, zapisanim v vrstici *Lastna oblika*.
- *Čas*: 12-urna ali 24-urna ura.
- *Teden se začne*: prvi dan v tednu v koledarjih.
- *Koledarski sistem* in *Prikaz koledarja*: kateri koledar pokaže okno Koledar in ali stoji ob gregorijanskem.

*Primer* pokaže datum in čas, zapisana tako, kot je izbrano.

## Urejevalnik/pregledovalnik

![Okno Nastavitve na strani Urejevalnik/pregledovalnik: možnosti urejevalnika, pregledovalnika, robovi, velikost tabulatorja, ločilo vrstic in nadomestno kodiranje](shots/settings-editor-viewer.svg)

S čim se začne novo okno urejevalnika ali pregledovalnika. Večino možnosti urejevalnika je mogoče za eno okno preklopiti v njegovem meniju *Možnosti*.

Možnosti urejevalnika:

- *Ustvari varnostne kopije*: shranjevanje z `F2` ohrani staro datoteko kot `NAME.bak`.
- *Backspace odmika*: `Backspace` v začetnih presledkih se vrne na zamik vrstice nad njo.
- *Samodejni oklepaji*: vpis `(`, `{` ali `[` vpiše tudi njegov par.
- *Samod. zamik*: `Enter` zamakne novo vrstico kot zgornjo.
- *Samod. prelom* in *Poravnaj ob prelomu*: vrstica, vpisana čez desni rob, se prelomi, vrstica, ki ostane, pa se razširi do roba.
- *Navpični bloki*: bloki se označujejo kot stolpci.
- *Optimalno polnjenje*: presledki, ki segajo do tabulatorskega mesta, se zapišejo kot tabulator.
- *Poudari vrstico* in *Poudari stolpec*: vrstica in stolpec kazalca sta poudarjena.
- *Trajni bloki*: blok ostane označen, ko se kazalka premakne. *Prepiši bloke*, ko je to izklopljeno: vpis in lepljenje nadomestita blok.
- *Zakleni datoteko*: urejevalnik drži zaklep na svoji datoteki, ki ga vidijo drugi programi.
- *Tipka Tab vstavi tab*: `Tab` vstavi znak tabulatorja, ne presledkov.
- *Številke vrstic*: vrstice so oštevilčene na levi.
- *Jezikovni strežnik*: nov urejevalnik odpre svoje besedilo na [jezikovnem strežniku](editor.md#jezikovni-strežniki), ki mu ga določa `lsp.ini`. Privzeto je izklopljeno, ker zažene program.
- *Vrstica možnosti*: spodnji okvir pokaže možnosti okna, klik pa eno od njih preklopi.

Možnosti pregledovalnika: *Heks način* odpre datoteke v šestnajstiškem prikazu, *Prelamljaj vrstice* prelomi dolge vrstice, *Vrstica možnosti* pa je kot v urejevalniku.

- *Levi rob*, *Desni rob*, *Odstavek*: robovi za [oblikovanje odstavkov](editor.md#robovi).
- *Velikost tabulatorja*: širina tabulatorja.
- *Format vrstic (ured.)*: konec vrstice, ki ga dobi nova datoteka.
- *Nadomestno kodiranje*: kot kaj urejevalnik prebere datoteko, ki ni UTF-8.

## Vrste pregledov

![Okno Nastavitve na strani Vrste pregledov: vsaka vrsta datotek, ki jo F3 pokaže posebej, s poljem za vklop in njenimi maskami datotek](shots/settings-viewer-types.svg)

Katere datoteke `F3` pokaže drugače kot njihovo besedilo: Markdown, reStructuredText in HTML kot stran, PDF kot njegovo besedilo, slike kot slike, CSV in TSV kot tabelo ter strukturirane datoteke (JSON, YAML, TOML, XML) kot drevo. Vsaka ima polje za vklop in vrstico [mask datotek](panels.md#datotečne-maske), ki pove, za katere datoteke velja. *Zbirke SQLite* je maska za datoteke, ki se odprejo kot zbirka podatkov.

## Plošči datotek

![Okno Nastavitve na strani Plošči datotek: obnašanje in možnosti prikaza plošč, desni gumb in pomnjenje nastavitev map](shots/settings-file-manager.svg)

Obnašanje:

- *Samodejno menjaj mapo*: plošča sledi kazalcu v drevesu ob njej.
- *Povleci-in-spusti iz stolpcev*: datoteke je mogoče z miško povleči iz plošče.
- *Pisk po kopiranju*: ko se kopiranje konča, zazvoni zvonec terminala.
- *ENTER odpre arhiv*: `Enter` na arhivu vstopi vanj kot v mapo.
- *ENTER priklopi slike diska*: `Enter` na datoteki `.iso` ali `.img` jo priklopi in odpre.
- *PRESLEDEK menja izbiro*, *DEL briše datoteke*, *BS - v nadrejeno mapo*: te tipke delujejo na plošči, dokler je ukazna vrstica prazna.
- *Uporabi ←/→ tipke*: puščice, `Home` in `End` urejajo ukazno vrstico z besedilom. Če je izklopljeno, to storijo s `Shift`.
- *Samodejno osveži plošči*: plošča ponovno prebere svojo mapo, ko se ta na disku spremeni.
- *F8 premakne v koš*: `F8` datoteke premakne v Koš namesto da bi jih izbrisal.
- *Ostale datoteke namizju*: `Enter` na datoteki, za katero ni nastavljen noben program, jo odpre v programu namizja.
- *Vrni na zadnji položaj*: ob vrnitvi v mapo se kazalec postavi tja, kjer je bil.
- *Širina stolpca Miller*: širina stolpca v prikazu Miller.

Prikaz:

- *Naslovi stolpcev*: vrstica z naslovi nad stolpci.
- *Ločilnik infa*: črta nad vsotami pod seznamom.
- *Znak označevanja* in *Znak*: označena datoteka je zaznamovana z znakom in kateri znak je.
- *Vrstica cilja povezave*: vrstica pod ploščo pokaže, kam kaže simbolna povezava.
- *Zastavice možnosti*: spodnji okvir pokaže možnosti plošče, klik pa eno od njih preklopi.
- *Stanje Gita*: v delovnem drevesu gita stanje vsake datoteke in veja v naslovu.

*Desni gumb* izbere, kaj naredi desni gumb miške v plošči: odpre priročni meni ali označuje datoteke. *Zapomni si nastavitve mape* izbere, katere mape obdržijo svoj vrstni red, prikaz, stolpce in masko datotek.

## Info plošča

![Okno Nastavitve na strani Info plošča: vrstice, ki jih pokaže informacijska plošča, vse potrjene](shots/settings-drive-info.svg)

Katere vrstice pokaže informacijska plošča (`Ctrl+L`): ime mape, njene vsote, datoteka pod kazalcem, podrobnosti o mediju, velikost nosilca, prost prostor in oznaka, pomnilnik računalnika ter informacijska datoteka mape.

## Privzeto za plošči

![Okno Nastavitve na strani Privzeto za plošči: vrstni red, vrstice pod seznamom, leva plošča in način plošče](shots/settings-panel-defaults.svg)

Kako se začneta plošči novega upravitelja datotek.

- *Vrstni red* in *Obratni vrstni red*: vrstni red, v katerem so datoteke navedene.
- *Velikost mape*: velikost vsake mape se prešteje in pokaže.
- *Trenutna datoteka*, *Izbrane datoteke*, *Vsote*, *Prost prostor*: vrstice pod seznamom.
- *Barve datotek*: datoteke so obarvane po vrsti.
- *Izvršljive najprej* in *Arhivi najprej*: te datoteke so navedene pred drugimi.
- *Leva plošča v novem upravitelju bo...*: plošča datotek, informacijska plošča, drevo ali nič.
- *Način plošče*: preprosti, podrobni ali seznamski prikaz.

## Stolpci

![Okno Nastavitve na strani Stolpci: stolpci za disk, za iskanje datotek in za arhiv](shots/settings-column-defaults.svg)

Kateri stolpci se pokažejo v podrobnem prikazu plošče, ločeno za tri vrste seznamov. `Alt+K` jih spremeni za eno ploščo; glejte [Nastavitev stolpcev](panels.md#nastavitev-stolpcev).

- *Disk*: mapa na disku ali strežniku. Stolpci so *Velikost*, *Atributi*, *Povezave* (koliko imen ima datoteka), *Lastnik* in *Datum*.
- *Iskanje*: seznam, s katerim [Najdi datoteko](panels.md#iskanje-datotek) napolni ploščo. Isti stolpci.
- *Arhivi*: znotraj arhiva. *Izv. velikost*, *Stisnjeno*, *Razmerje* (kako zelo je stisnjena), *Atributi*, *Lastnik* in *Datum*.

## Poudarjanje

![Okno Nastavitve na strani Poudarjanje: maske datotek petih skupin, ki jih plošči obarvata](shots/settings-highlight-groups.svg)

[Maske datotek](panels.md#datotečne-maske) petih skupin, ki jih plošči obarvata: *Slike*, *Zvok in video*, *Dokumenti*, *Izvorna koda* in *Začasne*. Datoteka, ki ustreza maski skupine, je navedena v barvi te skupine, dokler je za ploščo potrjeno *Barve datotek*. Same barve so del teme in se spreminjajo v *Možnosti > Barve* ([Barve](customizing.md#barve)).

Te skupine obarvajo imena v ploščah; katere barve dobi besedilo v datoteki v pregledovalniku in urejevalniku, določa `highlight.ini` ([Barvanje skladnje](editor.md#barvanje-sintakse)).

## Komunikacija

![Okno Nastavitve na strani Komunikacija: časi povezav, prenesene datoteke, integracija z namizjem, možnosti ssh in obvestila](shots/settings-remote.svg)

- *Keep-alive vsakih*: kako pogosto se pošlje sporočilo, da povezava s strežnikom ostane odprta.
- *Povezovanje čaka*: kako dolgo se čaka, da strežnik odgovori.
- *Zapri nedejavno povezavo po*: kako dolgo ostane neuporabljena povezava odprta.
- *Išči spremembe vsakih*: kako pogosto se mapa na strežniku preveri za spremembe.
- *Spremenjena prenesena datoteka gre nazaj*: ali se taka datoteka znova naloži: po vprašanju, vedno ali nikoli.
- *Integracija z namizjem*: storitve katerega namizja se uporabljajo za nosilce, povezave in odpiranje datotek.
- *Možnosti ssh oddaljene lupine*: besede, dodane ukazu `ssh` vsake oddaljene lupine.
- *Obvesti, ko se dolg postopek konča brez nadzora*: kako se namizju sporoči, da se je dolg postopek končal, ko je bil terminal v ozadju.

## Orodja

![Okno Nastavitve na strani Orodja: datoteke identitete age ter kako pogosto berejo seznam procesov, storitve in nadzor sistema](shots/settings-tools.svg)

- *Datoteke identitete age*: datoteke ključev, s katerimi `age` dešifrira.
- *Seznam procesov bere vsakih*, *Storitve berejo vsakih*, *Nadzor sistema bere vsakih*: kako pogosto se ta okna osvežijo.
- *Upravitelj storitev*: s katerim upraviteljem storitev se pogovarja okno Storitve.
- *Vrstice dnevnika za F3*: koliko dnevnika storitve `F3` odpre najprej.
