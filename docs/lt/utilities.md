# Įrankiai

## Redaguoti aplinką

*Įrankiai > Redaguoti aplinką* rodo aplinkos kintamuosius, kuriuos gauna iš Navigator paleistos programos, ir
leidžia juos keisti.

![Aplinkos kintamųjų redaktorius: kintamieji sąraše ir žymeklio nurodyto kintamojo reikšmė](shots/environment.svg)

- *Kintamieji* išvardija vardus. Žymeklio nurodyto kintamojo reikšmė yra eilutėje *Reikšmė*, kur galite ją
  redaguoti.
- *Pervadinti* suteikia kintamajam kitą vardą.
- *Pridėti* prideda naują kintamąjį.
- *Šalinti* pašalina žymeklio nurodytą kintamąjį.
- *OK* išsaugo pakeitimus; *Atšaukti* atmeta juos visus.

Pakeitimai nuo tada pasiekia programas, kurias paleidžia Navigator: išorinę peržiūros programą ir redaktorių,
naudotojo meniu komandas ir konsolės apvalkalą. Jie galioja, kol išeinate iš Navigator.

## Sistemos informacija

*Įrankiai > Sistemos informacija* rodo, kas yra kompiuteris: *Pagrindinė plokštė* ir procesorius, *Diskų įrenginiai*,
*Atmintis*, o skyriuje *Kita* -- sistema, jos branduolys, kompiuterio vardas ir kiek laiko jis veikia.

![Langas Sistemos informacija: pagrindinė plokštė, diskai, atmintis ir sistema](shots/system-information.svg)

## Kalendorius

*Įrankiai > Kalendorius* rodo mėnesį su pažymėta šiandiena. Po savaitėmis žymeklio nurodyta diena užrašoma
datos formatu, nustatytu [Šalis](settings.md#šalis) nustatymuose.

![Langas Kalendorius, rodantis 2026 m. sausį](shots/calendar.svg)

| Klavišas | Ką daro |
|---|---|
| Rodyklės | Judėti iš dienos į dieną |
| `PgUp`, `PgDn` | Ankstesnis ir kitas mėnuo |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Ankstesni ir kiti metai |
| `M`, `Y` | Pasirinkti mėnesį ar metus iš sąrašo |
| `T` | Eiti į šiandieną; taip pat mygtukas *Eiti į šiandienos datą* |
| `C` | Perjungti kitą kalendorių ir Grigaliaus |
| `Esc` | Uždaryti kalendorių |

Meniu *Kalendorius* turi tas pačias komandas ir dar dvi. *Kalendoriaus sistema* rodo mėnesį kitame kalendoriuje,
pavyzdžiui, žydų, islamo ar persų. *Kalendoriaus rodinys* nurodo, kas rodoma šalia Grigaliaus mėnesio: tik jo
mėnuo, po Grigaliaus mėnesiu jame užrašyta diena, jo mėnuo su po juo užrašyta Grigaliaus diena arba abu mėnesiai
greta.

## Simbolių lentelė

`Ctrl+B` arba *Įrankiai > Simbolių lentelė* randa simbolį ir įveda jį ten, kur yra žymeklis.

![Langas Simbolių lentelė: kairėje blokai, Basic Latin simboliai ir pasirinkto simbolio vardas bei kodai](shots/character-table.svg)

- *Paieška* randa simbolius pagal vardą, pavyzdžiui, `arrow` ar `euro`.
- Kairėje esantis sąrašas parenka simbolių grupę, o po juo esanti eilutė siaurina grupes pagal vardą.
- Dešinėje esantis tinklelis rodo grupę. Žymeklio nurodytas simbolis aprašomas apačioje.
- *Įterpti* įveda simbolį, o *Kopijuoti* įdeda jį į iškarpinę.

Terminale, nustatytame paprastiems ASCII simboliams, lentelė yra DOS Navigator *ASCII lentelė*: 256 simboliai su
žymeklio nurodyto simbolio kodu dešimtainiu ir hex pavidalu.

## SmartPad

`Alt+Q` arba *SmartPad* meniu `≡` atveria užrašų knygelę, kuri išlaikoma iš vienos sesijos į kitą. Kaskart ją
atvėrus, pabaigoje pridedama eilutė su data ir laiku, o žymeklis pastatomas po ja, todėl knygelė skaitoma kaip
žurnalas. Tai [redaktoriaus](editor.md) langas, kuris pats įrašomas jį uždarius.

## Sistemos meniu

Meniu `≡` meniu juostos kairiajame gale turi tai, kas priklauso visam Navigator.

| Punktas | Ką daro |
|---|---|
| *Apie* | Parodo versiją, licenciją ir autorių |
| *Komandų paletė* | Randa bet kurią [komandą](windows.md#komandų-paletė) pagal kelias jos raides |
| *Atnaujinti ekraną* | Iš naujo nupiešia visą ekraną ant to, ką ten paliko kita programa |
| *Ekrano poilsis* | Dabar paleidžia ekrano užsklandą |
| *Ekrano nuotrauka*, `Shift+Alt+Ins` | Nukopijuoja ekrano stačiakampį į iškarpinę |
| *Naudotojo ekranas*, `Alt+F5` | Rodo [konsolę](console.md#konsolė), kol paspaudžiamas klavišas |
| *Išvesties langas*, `Ctrl+O` | Paslepia langus, kad būtų galima rinkti konsolėje, ir juos grąžina |
| *SmartPad*, `Alt+Q` | Atveria [užrašų knygelę](#smartpad) |
| *Šiukšlinė įj./išj.* | Parodo arba paslepia šiukšlinę, į kurią numetami failai jiems pašalinti |
| *Žaidimas*, `Alt+F9` | Atveria [žaidimą](game.md) |

`Alt+X` išeina iš Navigator. Prieš tai paklausia; *Neklausti vėl* klausime arba *Išėjimo patvirtinimas*
[Patvirtinimų](settings.md#patvirtinimai) puslapyje klausimą išjungia.
