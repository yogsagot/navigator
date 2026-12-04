# Katalogų medžiai

Medis rodo katalogus, o juose esantys katalogai įtraukti žemiau.

| Klavišas | Ką daro |
|---|---|
| `Up`, `Down` | Judinti žymeklį |
| `Right` | Atverti katalogą ir įeiti į jį |
| `Left` | Pereiti į katalogą, kuriame jis yra |
| `+`, `-` arba `Space` | Atverti arba užverti katalogą |
| `*` | Atverti visus katalogus |
| `Enter` | Pasirinkti katalogą |
| `Ctrl+S` | Paieška: įveskite vardo pradžią; `/` tęsia paiešką rasto katalogo viduje |

Medis rodo paslėptus katalogus, kai juos rodo skydelis (`Ctrl+H`).

## Medis prie skydelio

`Ctrl+T` deda medį vietoje neaktyvaus skydelio. Jis seka aktyvų skydelį, o skydelis seka jį: žymeklį medyje
palikus ties katalogu, tas katalogas parodomas skydelyje. Jei nustatymų puslapyje
[Failų skydeliai](settings.md#failų-skydeliai) nepažymėta *Automatinis katalogo keitimas*, tai daro tik `Enter`.

![Katalogų medis skydelio vietoje, po juo katalogo kelias ir jame esančių failų skaičius](shots/tree-panel.svg)

## Katalogo keitimas

`Alt+T` atveria dėžėje medį, iš kurio pasirenkamas aktyvaus skydelio katalogas. *NKat* sukuria katalogą po
žymekliu, o *Atnaujinti* iš naujo nuskaito medį.

![Dėžė Katalogo pasirinkimas: kairėje medis su žymekliu ties src, dešinėje jo mygtukai](shots/change-directory.svg)

## Medžio langas

![Langas Katalogų medis: projekto katalogai, src atvertas ir po žymekliu, apačioje jame esančių failų skaičius ir dydis](shots/tree-window.svg)

*Diskas > Katalogų medis* atveria medį atskirame darbalaukio lange, kuris lieka atviras jums dirbant kitur.
`Enter` ties katalogu nusiunčia ten aktyvios failų tvarkytuvės aktyvų skydelį. Lange yra savas meniu *Medis*, su
punktais *Atnaujinti* (`Ctrl+R`), *Greita paieška* (`Ctrl+S`) ir *Užverti*; `Esc` taip pat jį užveria.

## Katalogų dydžiai

*Diskas > Katalogų dydžiai* išmatuoja aktyvaus skydelio katalogą ir išvardija jo turinį pagal dydį, kad matytumėte,
kas užima vietą.

![Langas Katalogų dydžiai: kiekvieno įrašo dydis, jo dalis juosta ir kiek jame įrašų, didžiausi pirma](shots/directory-sizes.svg)

| Klavišas | Ką daro |
|---|---|
| `Enter`, `Right` | Įeiti į katalogą |
| `Backspace`, `Left` | Išeiti atgal |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Rikiuoti pagal vardą, dydį, įrašų skaičių; dar kartą apverčia |
| `Ctrl+A` | Perjungti tarp turinio dydžio ir diske užimamos vietos |
| `F8`, `Del` | Šalinti, kaip skydelyje |
| `Ctrl+R` | Matuoti iš naujo |
