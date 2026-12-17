# Dokumentai

Papildinys documents leidžia F3 skaityti knygas, biuro dokumentus, užrašų knygeles, reStructuredText ir PDF. Jie
atveriami peržiūros programos *Žymėjimo rodinys* režimu, išdėstyti taip, kaip HTML puslapis: antraštės, pastraipos,
sąrašai, rėmelio simboliais nubraižytos lentelės ir nuorodos, kuriomis galima pereiti. `Shift+F3` arba
`Peržiūra > Žymėjimo rodinys` grąžina paties failo baitus.

| Failai | Kas rodoma |
|---|---|
| `.epub` | EPUB knyga: jos pavadinimas, tada visi skyriai skaitymo tvarka |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Word dokumentas: antraštės, numeruoti ir ženklinti sąrašai, lentelės, paryškintas ir kursyvas, nuorodos, tada išnašos ir galinės išnašos |
| `.odt`, `.ott` | OpenDocument tekstas: antraštės, sąrašai, lentelės, nuorodos, tada pastabos |
| `.ods`, `.ots` | OpenDocument skaičiuoklė: kiekvienas lapas kaip antraštė ir lentelė to, ką rodo jo langeliai, daugiausia 2000 eilučių ir 256 stulpeliai |
| `.odp`, `.otp` | OpenDocument pateiktis: kiekviena skaidrė kaip antraštė ir jos tekstas |
| `.fb2`, `.fb2.zip` | FictionBook knyga: pavadinimas, autoriai, anotacija, tada jos skyriai, eilėraščiai ir epigrafai |
| `.ipynb` | Jupyter užrašų knygelė: jos Markdown langeliai, kiekvienas kodo langelis, nuspalvintas branduolio kalba, ir tai, ką langelis išspausdino |
| `.rst`, `.rest` | reStructuredText puslapis: skyriai, sąrašai, lentelės, literalūs blokai ir nuorodos, nuskaityti su docutils |
| `.pdf` | PDF tekstas, puslapis po puslapio, nuskaitytas su pypdf. Paveikslėliai praleidžiami, o `F7` neranda PDF teksto, kuris yra suspaustas failo viduje |

Tai, ką išdėsto tekstų rengyklė, – šriftai, puslapių lūžiai, paveikslėliai, stulpeliai – nerodoma; paveikslėlis
rodomas kaip jo aprašas laužtiniuose skliaustuose, jei jį turi. Atveriamas iki 64 MiB failas; nuskaitomas tik jo
tekstas.

Failas, kuris nėra tai, ką sako jo pavadinimas, arba yra sugadintas, atveriamas kaip puslapis, nurodantis priežastį.
Taip pat atveriamas šifruotas dokumentas arba toks, kurio dalys išpakuotos užimtų daug daugiau, nei telpa faile.

## Nustatymai

*Parinktys > Nustatymai > Dokumentai* nurodo, ar F3 atvaizduoja reStructuredText ir PDF ir kokius failų vardus kiekvienas
ima, kaip kaukes, atskirtas `;`. Išjungtas formatas atveriamas kaip paties failo tekstas. Pakeitimai galioja nuo kito
failo, kurį atveria F3.
