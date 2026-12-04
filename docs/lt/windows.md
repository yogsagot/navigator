# Langai

Failų tvarkytuvės, peržiūros, redaktoriai ir įrankiai kiekvienas atsiveria savo lange darbalaukyje. Meniu *Langas*
juos išdėsto.

## Darbas su langais

| Klavišas | Ką daro |
|---|---|
| `F9` | Pereiti į kitą langą |
| `Shift+F9` | Pereiti į ankstesnį langą |
| `Alt+0` | Parodyti langų sąrašą |
| `Alt+Z` | Išplėsti langą per visą darbalaukį ir atgal |
| `Ctrl+F5` | Perkelti langą rodyklėmis arba keisti dydį su `Shift` ir rodyklėmis; `Enter` palieka, `Esc` grąžina atgal |
| `Ctrl+F4` | Užverti langą |

*Langas > Išklotinė* ir *Kaskada* išdėsto visus langus iš karto, o *Užverti visus* užveria juos visus. Pele langą
tempkite už viršutinio krašto, dydį keiskite už apatinio dešiniojo kampo, o spustelėjus langą jis iškeliamas į
priekį.

Kiekvienas langas turi numerį, rodomą langų sąraše.

## Du vieno teksto rodiniai

*Langas > Naujas rodinys* arba *Redaktorius > Failas > Naujas rodinys* atveria antrą langą priekyje esančio
redaktoriaus tekstui. Abu rodo tą patį tekstą: ką įvedate viename, pasirodo kitame, ir jie dalijasi viena atšaukimo
istorija ir vienu įrašymu. Kiekvienas turi savo žymeklį, slinkimą ir bloką, todėl galite dirbti dviejose ilgo
failo vietose vienu metu.

## Operacijos fone

Kopijavimą, perkėlimą ar šalinimą galima nusiųsti į foną mygtuku *Fonas* jo eigos dėžėje. Tuomet procentas meniu
juostoje rodo, kiek atlikta, o `?` rodo, kad laukiama atsakymo. *Langas > Operacija fone* arba spustelėjimas ties
procentu vėl iškelia eigos dėžę; kai vyksta daugiau nei viena operacija, pirma išvardija jas, seniausią pirma,
žymeklį palikdama ties ta, kuri laukia atsakymo.

## Darbalaukio įrašymas

*Parinktys > Įrašyti darbalaukį* išsaugo atvertus langus: kiekvieną failų tvarkytuvę su jos skydelių katalogais,
rodiniais ir rikiavimu, kiekvieną redaktorių su failu ir vieta, kiekvieną peržiūrą su failu ir vieta, kiekvieną
lentelę su jos įrašu, medžio langą, langą Tomai, skaičiuotuvą, kalendorių ir kur yra kiekvienas langas.
*Parinktys > Įkelti darbalaukį* užveria dabar atvertus langus ir grąžina išsaugotus; aktyvus skydelis lieka dabartiniame
kataloge, nebent nustatymų puslapyje [Paleidimas](settings.md#paleidimas) pažymėta *Išlaikyti katalogą*. Kai ten
pažymėta *Automatiškai įrašyti darbalaukį*, darbalaukis įrašomas išeinant ir grąžinamas kitą kartą paleidus;
[komandų eilutėje](command-line.md) nurodyti katalogai turi pirmenybę prieš įrašytus.

## Langų sąrašas

`Alt+0` arba *Langas > Sąrašas* išvardija atvertus langus, priekyje esantį pirmą.

![Dėžė Langų tvarkytuvė su keturiais langais: redaktoriumi, peržiūra, skaičiuotuvu ir failų tvarkytuve](shots/window-list.svg)

- *OK* arba `Enter` pereina į langą po žymekliu.
- Skaitmuo iškart pereina į langą su tuo numeriu.
- *Užverti* užveria langą po žymekliu. Sąrašas lieka atviras, todėl galite užverti kelis.
- *Atšaukti* viską palieka kaip yra.

## Komandų paletė

`Alt+Shift+P` arba *Komandų paletė* meniu `≡` išvardija kiekvieną komandą, kuri taikoma toje vietoje, kur esate:
meniu punktus, tarp jų ir aktyvaus lango savus, ir komandas, kurias vykdo tik klavišas. Kiekviena rodoma su savo
klavišu, o negalima vykdyti dabar rodoma pilka.

![Komandų paletė su įvesta „copy“ ir trimis ją atitinkančiomis komandomis](shots/command-palette.svg)

Įveskite kelias komandos raides iš eilės, kad sąrašas susiaurėtų. `Enter` vykdo komandą po žymekliu, o `Esc`
užveria sąrašą.
