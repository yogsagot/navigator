# Nustatymai

*Parinktys > Nustatymai* talpina visus nustatymus penkiolikoje puslapių. `Ctrl+PgUp` ir `Ctrl+PgDn` keičia
puslapius; punktai *Parinktys > Konfigūracija* ir *Parinktys > Failų tvarkytuvė* atveria langą jau ties savo
puslapiu. Užvedus pelę ant parinkties, parodoma, ką ji daro.

*OK* pakeitimus pritaiko iš karto ir įrašo į `navigator.ini`. *Atšaukti* jų atsisako.

![Nustatymų langas ties puslapiu Patvirtinimai, puslapių kortelės viršuje](shots/settings.svg)

## Sistema

![Nustatymų langas ties puslapiu Sistema: parinktys, laikinas katalogas, ką daryti netikėto gedimo atveju, pranešimas apie stabdį ir root prieiga](shots/settings-system.svg)

- *Vidinis redaktorius* ir *Vidinė peržiūra*: `F4` ir `F3` naudoja paties Navigator redaktorių ir peržiūrą. Išjungus,
  jie paleidžia programą, nurodytą `$EDITOR` ir `$PAGER`.
- *Sistemos iškarpinė*: kopijuoja į darbalaukio iškarpinę ir iš jos įdeda. Išjungus, Navigator laiko savo
  iškarpinę.
- *Rodyti paslėptus failus*: naujas skydelis rodo paslėptus failus. `Ctrl+H` perjungia vieną skydelį.
- *Sync po kopijavimo*: kiekvienas nukopijuotas failas įrašomas į diską, kol laikoma, kad jis baigtas.
- *Vidinis terminalas*: `Ctrl+O` rodo konsolę Navigator viduje. Išjungus, visas terminalas atiduodamas apvalkalui.
- *Komandų langai išdidinti* ir *Komandų langai modalūs*: kaip atsidaro atskirame lange paleista komanda.
- *Laikinas katalogas*: kur dedami laikini failai. Tuščia reiškia `$TMPDIR`.
- *Netikėti gedimai*: netikėta klaida arba parodo pranešimą su išsamia informacija, arba išjungia Navigator ir
  ją išspausdina.
- *Pranešti apie stabdį po*: kiek sekundžių Navigator gali nereaguoti, kol priežastis įrašoma į `errors.log`.
- *Root prieiga*: kaip veiksmą, kuriam buvo atsisakyta leidimo, galima pakartoti kaip root: per `sudo`, per
  `pkexec` arba niekada.
- *Root atvira neveikiant*: kiek minučių root prieiga lieka atvira po paskutinio naudojimo. Žr.
  [Darbas kaip root](as-root.md).

## Paleidimas

![Nustatymų langas ties puslapiu Paleidimas: paleidimo ir išjungimo parinktys](shots/settings-startup.svg)

- *Automatiškai paleisti naudotojo meniu*: naudotojo meniu (`F2`) atsidaro, kai paleidžiamas Navigator.
- *Valyti istoriją*: istorijos įrašai, kurie nėra prisegti, pašalinami kiekvieną kartą paleidus.
- *Išeiti po valandos neveiklumo*: Navigator užsidaro po valandos be klavišo paspaudimo ar spustelėjimo.
- *Automatiškai įrašyti darbalaukį*: langai įrašomi išeinant ir grąžinami kitą kartą paleidus.
- *Išlaikyti katalogą*: aktyvus skydelis po komandos ir atkurtame darbalaukyje išlaiko savo katalogą.

## Sąsaja

![Nustatymų langas ties puslapiu Sąsaja: ekrano parinktys, istorijos dydis ir patarimų delsa, taip pat kalba, spalvos, glifai, žymės, kryptis, kortelės ir langų juosta](shots/settings-interface.svg)

- *Laikrodis*, *Slėpti meniu juostą*, *Slėpti klavišų juostą*: laikrodis meniu juostoje, pati meniu juosta iki
  `F10` ir klavišų juosta apatinėje eilutėje.
- *ESC naudotojo ekranui*: `Esc` tuščioje komandų eilutėje parodo konsolę iki kito klavišo.
- *Slėpti komandų eilutę* ir *Automatiškai slėpti komandų eilutę*: slepia komandų eilutę visada arba kol ji tuščia.
- *Bloko žymeklis įterpiant*: bloko formos žymeklis komandų eilutėje.
- *Redaktoriaus vieta* ir *Peržiūros vieta*: failas vėl atsidaro tame pačiame lange ir toje pačioje vietoje, kur
  buvo paliktas.
- *Redagavimo istorija*, *Peržiūros istorija*, *Katalogų istorija*: saugo sąrašus, kuriuos rodo `Alt+PgUp`,
  `Alt+PgDn` ir `Alt+Backspace`.
- *Istorijos dydis*: kiek įrašų saugo kiekvienas istorijos sąrašas.
- *Patarimų delsa (ms)*: kiek laiko pelė turi pastovėti, kad būtų parodytas patarimas; 0 reiškia, kad patarimų nėra.
- *Kalba*: antraščių ir pranešimų kalba.
- *Spalvos*: kiek spalvų siųsti į terminalą.
- *Glifai*: kokie simboliai laikomi esantys terminalo šrifte: paprastas ASCII, Unicode arba Nerd Font piktogramos.
- *Blankinti už dialogų*: tai, kas yra už dialogo, nupiešiama blankiai.
- *Žymės*: kaip piešiami žymimieji langeliai ir perjungikliai.
- *Teksto kryptis*: iš kairės į dešinę, iš dešinės į kairę arba taip, kaip skaitoma kalba.
- *Kortelės*: kur šis langas rodo savo korteles.
- *Langai meniu*: ar atidaryti langai išvardijami meniu juostoje, pagal numerį ar su pavadinimais.

## Patvirtinimai

Kiekvienas langelis verčia Navigator paklausti prieš veiksmą: vieno failo šalinimą, kelių failų šalinimą,
netuščio katalogo šalinimą, tik skaitomų failų šalinimą, katalogo, kurį nurodo kopijavimas, sukūrimą,
nutempimą, išėjimą, įrašymą redaktoriuje, žymelės šalinimą ir komandų lango, kuriame komanda dar vykdoma,
užvėrimą.

## Užsklandos

![Nustatymų langas ties puslapiu Užsklandos: pasirinktos ir galimos ekrano užsklandos bei laikas iki paleidimo](shots/settings-savers.svg)

Ekrano užsklanda perima ekraną, kai tam tikrą laiką nebuvo nei klavišo paspaudimo, nei spustelėjimo.

- *Pasirinktos* užsklandos keičia viena kitą. *Pridėti* perkelia užsklandą iš sąrašo *Galimos*, o *Šalinti*
  ją išima.
- *Laikas* yra, kiek laukti, arba *Niekada*.
- *Iškviesti pele*: pelės rodyklė, nuvesta į viršutinį dešinįjį kampą, iš karto paleidžia užsklandą; kol ji
  apatiniame dešiniajame kampe, užsklanda nepasileidžia.

## Šalis

![Nustatymų langas ties puslapiu Šalis: datos formatas, laikas, savaitės pirma diena, kalendorius ir pavyzdys](shots/settings-country.svg)

- *Datos formatas*: tvarka, kuria rašomos datos, arba *Savas*, kai formatas užrašomas eilutėje *Savas formatas*.
- *Laikas*: 12 arba 24 valandų laikrodis.
- *Savaitė nuo*: pirma savaitės diena kalendoriuose.
- *Kalendoriaus sistema* ir *Kalendoriaus rodinys*: kokį kalendorių rodo kalendoriaus langas ir ar jis rodomas
  šalia Grigaliaus kalendoriaus.

*Pavyzdys* parodo datą ir laiką, užrašytus pagal pasirinkimą.

## Redaktorius/peržiūra

![Nustatymų langas ties puslapiu Redaktorius/peržiūra: redaktoriaus ir peržiūros parinktys, paraštės, tabuliacijos dydis, eilučių skyriklis ir atsarginė koduotė](shots/settings-editor-viewer.svg)

Nuo ko pradeda naujas redaktoriaus ar peržiūros langas. Daugelį redaktoriaus parinkčių galima perjungti vienam
langui jo meniu *Parinktys*.

Redaktoriaus parinktys:

- *Atsarginės kopijos*: įrašant su `F2` senas failas paliekamas kaip `NAME.bak`.
- *Backspace mažina įtrauką*: `Backspace` pradiniuose tarpuose grįžta iki aukščiau esančios eilutės įtraukos.
- *Automatiniai skliaustai*: įvedus `(`, `{` ar `[`, įvedama ir jo pora.
- *Auto įtrauka*: `Enter` naują eilutę įtraukia kaip aukščiau esančią.
- *Auto laužymas* ir *Lygiavimas laužiant*: už dešiniosios paraštės parašyta eilutė laužoma, o paliktoji eilutė
  išplečiama iki paraštės.
- *Vertikalūs blokai*: blokai žymimi kaip stulpeliai.
- *Optimalus užpildymas*: tarpai, siekiantys tabuliacijos stabdą, rašomi kaip tabuliavimo ženklas.
- *Eilutės paryškinimas* ir *Stulpelio paryškinimas*: paryškinama žymeklio eilutė ir stulpelis.
- *Nuolatiniai blokai*: blokas lieka pažymėtas, kai žymeklis juda. *Blokų perrašymas*, kai tai išjungta: rašymas
  ir įdėjimas pakeičia bloką.
- *Failo užrakinimas*: redaktorius laiko savo failo užraktą, kurį mato kitos programos.
- *Tab klavišas įterpia tab*: `Tab` įterpia tabuliavimo ženklą, o ne tarpus.
- *Eilučių numeriai*: eilutės sunumeruojamos kairėje.
- *Kalbos serveris*: naujas redaktorius atveria savo tekstą [kalbos serveryje](editor.md#kalbos-serveriai), kurį
  jam nurodo `lsp.ini`. Pagal nutylėjimą išjungta, nes paleidžiama programa.
- *Parinkčių juosta*: apatinis rėmelis rodo lango parinktis, o spustelėjimas vieną jų perjungia.

Peržiūros parinktys: *Hex režimas* atveria failus šešioliktainiu rodiniu, *Eilučių laužymas* laužo ilgas
eilutes, o *Parinkčių juosta* yra tokia pati kaip redaktoriaus.

- *Kairė paraštė*, *Dešinė paraštė*, *Pastraipa*: paraštės [pastraipų formatavimui](editor.md#paraštės).
- *Tabuliacijos dydis*: tabuliavimo ženklo plotis.
- *Eil. pabaiga (redakt.)*: eilutės pabaiga, suteikiama naujam failui.
- *Atsarginė koduotė*: kaip redaktorius skaito failą, kai jis nėra UTF-8.

## Peržiūros tipai

![Nustatymų langas ties puslapiu Peržiūros tipai: kiekviena failų rūšis, kurią F3 rodo ypatingai, su langeliu jai įjungti ir jos failų kaukėmis](shots/settings-viewer-types.svg)

Kuriuos failus `F3` rodo kitaip nei jų tekstą: Markdown, reStructuredText ir HTML kaip puslapį, PDF kaip jo
tekstą, paveikslėlius kaip paveikslėlius, CSV ir TSV kaip lentelę, o struktūrizuotus failus (JSON, YAML, TOML,
XML) kaip medį. Kiekvienas turi langelį jam įjungti ir [failų kaukių](panels.md#failų-kaukės) eilutę, nurodančią,
kuriems failams jis taikomas. *SQLite duomenų bazės* yra kaukė failams, atveriamiems kaip duomenų bazė.

## Failų skydeliai

![Nustatymų langas ties puslapiu Failų skydeliai: skydelių elgsena ir rodymo parinktys, dešinysis mygtukas ir katalogų nustatymų įsiminimas](shots/settings-file-manager.svg)

Elgsena:

- *Automatinis katalogo keitimas*: skydelis seka žymeklį gretimame medyje.
- *Vilkimas iš stulpelių*: failus iš skydelio galima tempti pele.
- *Pyptelėjimas po kopijavimo*: pasibaigus kopijavimui suskamba terminalo skambutis.
- *ENTER atveria archyvą*: `Enter` ant archyvo įeina į jį kaip į katalogą.
- *ENTER prijungia atvaizdžius*: `Enter` ant `.iso` ar `.img` failo jį prijungia ir atveria.
- *SPACE perjungia žymėjimą*, *DEL šalina failus*, *BS - į tėvinį katalogą*: šie klavišai veikia skydelį, kol
  komandų eilutė tuščia.
- *←/→ klavišai*: rodyklės, `Home` ir `End` redaguoja komandų eilutę, kurioje yra teksto. Išjungus, tai daroma su
  `Shift`.
- *Automatinis atnaujinimas*: skydelis iš naujo perskaito katalogą, kai šis pasikeičia diske.
- *F8 perkelia į šiukšlinę*: `F8` failus perkelia į šiukšlinę, užuot juos pašalinęs.
- *Kitus failus darbalaukiui*: `Enter` ant failo, kuriam nenustatyta programa, atveria jį darbalaukio programa.
- *Žymeklis grįžta į vietą*: sugrįžus į katalogą žymeklis pastatomas ten, kur buvo paliktas.
- *Miller stulpelio plotis*: stulpelio plotis Miller rodinyje.

Rodymas:

- *Stulpelių antraštės*: antraštės eilutė virš stulpelių.
- *Info skirtukas*: linija virš sumų po sąrašu.
- *Žymėjimo simbolis* ir *Ženklas*: pažymėtas failas pažymimas ženklu, ir kuriuo.
- *Nuorodos tikslo eilutė*: eilutė po skydeliu parodo, kur rodo simbolinė nuoroda.
- *Parinkčių vėliavėlės*: apatinis rėmelis rodo skydelio parinktis, o spustelėjimas vieną jų perjungia.
- *Git būsena*: git darbo medyje – kiekvieno failo būsena, o šaka – pavadinime.

*Dešinysis* mygtukas parenka, ką skydelyje daro dešinysis pelės mygtukas: atveria kontekstinį meniu arba žymi
failus. *Katalogo nustatymų įsiminimas* parenka, kurie katalogai išsaugo savo rūšiavimo tvarką, rodinį, stulpelius
ir failų kaukę.

## Info skydelis

![Nustatymų langas ties puslapiu Info skydelis: eilutės, kurias rodo informacijos skydelis, visos pažymėtos](shots/settings-drive-info.svg)

Kurias eilutes rodo informacijos skydelis (`Ctrl+L`): katalogo pavadinimą, jo sumas, failą po žymekliu, laikmenos
duomenis, tomo dydį, laisvą vietą ir žymę, kompiuterio atmintį ir katalogo informacijos failą.

## Skydelių numatytieji

![Nustatymų langas ties puslapiu Skydelių numatytieji: rūšiavimo tvarka, eilutės po sąrašu, kairysis skydelis ir skydelio režimas](shots/settings-panel-defaults.svg)

Kaip prasideda naujos failų tvarkytuvės skydeliai.

- *Tvarka* ir *Atvirkštinė tvarka*: tvarka, kuria išvardijami failai.
- *Katalogo ilgis*: kiekvieno katalogo dydis suskaičiuojamas ir parodomas.
- *Dabartinis failas*, *Pažymėti failai*, *Sumos*, *Laisva vieta*: eilutės po sąrašu.
- *Failų paryškinimas*: failai nuspalvinami pagal tipą.
- *Vykdomieji pirma* ir *Archyvai pirma*: tokie failai išvardijami prieš kitus.
- *Kairysis skydelis naujoje tvark. bus...*: failų skydelis, informacijos skydelis, medis arba nieko.
- *Režimas*: paprastas, išsamus arba sąrašo rodinys.

## Stulpeliai

![Nustatymų langas ties puslapiu Stulpeliai: stulpeliai diskui, failų paieškai ir archyvui](shots/settings-column-defaults.svg)

Kuriuos stulpelius skydelis rodo išsamiame rodinyje, atskirai trims sąrašų rūšims. `Alt+K` juos pakeičia vienam
skydeliui; žr. [Stulpelių nustatymas](panels.md#stulpelių-sąranka).

- *Diskas*: katalogas diske ar serveryje. Stulpeliai yra *Dydis*, *Atributai*, *Nuorodos* (kiek vardų turi
  failas), *Savininkas* ir *Data*.
- *Paieška*: sąrašas, kuriuo [failų paieška](panels.md#failo-paieška) užpildo skydelį. Tie patys stulpeliai.
- *Archyvai*: archyvo viduje. *Pradinis dydis*, *Suglaud. dydis*, *Santykis* (kiek suglaudinta), *Atributai*,
  *Savininkas* ir *Data*.

## Paryškinimas

![Nustatymų langas ties puslapiu Paryškinimas: penkių grupių, kurias skydeliai spalvina, failų kaukės](shots/settings-highlight-groups.svg)

Penkių grupių, kurias skydeliai spalvina, [failų kaukės](panels.md#failų-kaukės): *Paveikslėliai*, *Garsas ir
vaizdas*, *Dokumentai*, *Išeities kodas* ir *Laikini failai*. Failas, atitinkantis grupės kaukę, išvardijamas tos
grupės spalva, kol skydeliui pažymėta *Failų paryškinimas*. Pačias spalvas nustato tema, jos keičiamos per
*Parinktys > Spalvos* ([Spalvos](customizing.md#spalvos)).

Šios grupės spalvina pavadinimus skydeliuose; kokias spalvas tekstas failo viduje gauna peržiūroje ir redaktoriuje,
nustatoma `highlight.ini` ([Sintaksės paryškinimas](editor.md#sintaksės-paryškinimas)).

## Ryšiai

![Nustatymų langas ties puslapiu Ryšiai: ryšių trukmės, atsisiųsti failai, integracija su darbalaukiu, ssh parinktys ir pranešimai](shots/settings-remote.svg)

- *Keep-alive kas*: kaip dažnai siunčiamas pranešimas, kad ryšys su serveriu liktų atviras.
- *Jungimasis laukia*: kiek laukti serverio atsakymo.
- *Užverti neveikiantį ryšį po*: kiek laiko nenaudojamas ryšys lieka atviras.
- *Tikrinti pakeitimus kas*: kaip dažnai tikrinama, ar pasikeitė serverio katalogas.
- *Programos pakeistas failas grąžinamas*: ar toks failas įkeliamas atgal: pasiteiravus, visada ar niekada.
- *Integracija su darbalaukiu*: kurio darbalaukio paslaugos naudojamos tomams, ryšiams ir failams atverti.
- *Nuotolinio apvalkalo ssh parinktys*: žodžiai, pridedami prie kiekvieno nuotolinio apvalkalo `ssh` komandos.
- *Pranešti, kai ilga operacija baigiasi nestebima*: kaip darbalaukiui pranešama, kad ilga operacija baigėsi, kol
  terminalas buvo fone.

## Įrankiai

![Nustatymų langas ties puslapiu Įrankiai: age tapatybės failai ir kaip dažnai skaito procesų sąrašas, paslaugos ir sistemos monitorius](shots/settings-tools.svg)

- *Age tapatybės failai*: raktų failai, kuriais iššifruoja `age`.
- *Procesų sąrašas skaito kas*, *Paslaugos skaito kas*, *Sistemos monitorius skaito kas*: kaip dažnai šie langai
  atsinaujina.
- *Paslaugų tvarkytuvė*: su kuria paslaugų tvarkytuve bendrauja langas Paslaugos.
- *Žurnalo eilutės F3 rodyti*: kiek paslaugos žurnalo `F3` parodo iš pradžių.
