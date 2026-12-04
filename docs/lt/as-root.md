# Darbas kaip root

Kai veiksmas diske atmetamas dėl teisių trūkumo, Navigator gali jį pakartoti kaip root. Jis paprašo jūsų slaptažodžio per `sudo` arba leidžia paprašyti `pkexec`. Slaptažodis nesaugomas, tačiau root prieiga lieka atverta kelias minutes po paskutinio veiksmo ir užveriama, kai Navigator išjungiamas.

## Klausimas Kaip root

Kai kopijavimas, perkėlimas, šalinimas, pervadinimas, katalogo ar nuorodos kūrimas, atributų keitimas, įrašymas redaktoriuje ar failo skaitymas atmetamas, pranešime siūloma *Kaip root*: šalia *Praleisti* ir *Atšaukti*, kai dar yra failų, su kuriais galima tęsti, kaip kopijuojant ar šalinant, ir šalia vien *Atšaukti* kitais atvejais. Pasirinkite tai, įveskite slaptažodį, ir veiksmas bus pakartotas kaip root -- taip pat ir kiekvienas vėlesnis tos pačios operacijos veiksmas, nebeklausiant.

Įėjimas į katalogą, kurio negalite skaityti, užduoda tą patį klausimą. Atsakius skydelis rodo katalogą kaip root: jo kelias rodomas kaip `root:///path`, o kopijavimas, šalinimas, peržiūra, redagavimas ir kita ten veikia kaip bet kur kitur. Komandos, kurios būtų vykdomos kaip jūs, o ne kaip root, pavyzdžiui, *Į skydelį* ir *Rodyti kietas nuorodas*, ten pilkinamos. Pakilus į katalogą, kurį galite skaityti, skydelis grįžta į diską.

## Root prieiga

*Įrankiai > Atverti root prieigą* vieną kartą paprašo slaptažodžio ir palaiko root prieigą atvertą: kol ji neužverta, katalogas, kurio negalite skaityti, atveriamas kaip root nieko neklausiant, o [konsolė](console.md) paleidžia root apvalkalą, kuris seka skydelį. Kol ji atverta, *ROOT* rodoma meniu juostoje šalia laikrodžio, o klavišų juostoje, kai meniu juosta paslėpta arba rodoma konsolė.

*Įrankiai > Užverti root prieigą* -- tas pats punktas, pervadintas, kol root prieiga atverta -- arba spustelėjimas ant *ROOT* ją užveria: skydeliai, naršę kaip root, grįžta į diską, o konsolė grįžta į jūsų pačių apvalkalą.

Root prieiga taip pat užsiveria pati, kai kurį laiką nenaudojama, ir visada, kai Navigator išjungiamas.

## Nustatymai

Nustatymų puslapyje [Sistema](settings.md#sistema):

- *Root prieiga* parenka, kaip tapti root: *Auto* naudoja `sudo`, o jei jo nėra, `pkexec`; *sudo* ir *pkexec* naudoja tik tą vieną; *Niekada nesiūlyti* tai išjungia. Su *Niekada nesiūlyti* arba kai neįdiegta nė viena programa niekas nesiūlo *Kaip root*.
- *Root atvira neveikiant* nurodo, kiek minučių root prieiga lieka atverta po paskutinio veiksmo. Su `0` ji užsiveria, vos tik baigiasi kiekviena operacija.

Kai Navigator jau paleistas kaip root, nieko nesiūloma: kiekvienas veiksmas yra root.
