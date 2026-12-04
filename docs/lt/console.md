# Komandų eilutė ir konsolė

Po skydeliais yra komandų eilutė, o už langų -- konsolė: terminalas, kuriame veikia jūsų apvalkalas.

## Komandų eilutė

Viskas, ką renkate, kol klaviatūra priklauso skydeliui, patenka į komandų eilutę. `Enter` vykdo ją apvalkale
aktyvaus skydelio kataloge, o išvestis rodoma konsolėje.

![Komandų eilutė su surinkta „cat s“ ir dviejų ją užbaigiančių vardų sąrašas](shots/completion.svg)

| Klavišas | Ką daro |
|---|---|
| `Enter` | Vykdyti komandą |
| `Ctrl+Enter` | Įterpti į eilutę failo po žymekliu vardą |
| `Ctrl+E`, `Ctrl+X` | Prisiminti ankstesnę ir kitą komandą |
| `Tab` | Užbaigti renkamą žodį, kai eilutėje yra teksto |
| `Esc` | Išvalyti eilutę |

Kol eilutėje yra teksto, `Left`, `Right`, `Home` ir `End` ją redaguoja. `Enter` ant skydelyje esančios programos
ją paleidžia.

Po komandos skydeliai iš naujo nuskaito savo katalogus, o aktyvus skydelis seka apvalkalą, jei komanda
pakeitė katalogą.

## Konsolė

`Ctrl+O` paslepia langus ir parodo konsolę; dar kartą paspaudus `Ctrl+O` langai grįžta. Kol langai paslėpti,
klavišai atitenka apvalkalui arba jame veikiančiai programai.

![Konsolė: dvi apvalkalo eilutėje surinktos komandos, ls -l ir git status --short, su jų išvestimi, o apačioje komandų eilutė](shots/console.svg)

`Shift+PgUp` ir `Shift+PgDn` slenka atgal per tai, ką konsolė yra rodžiusi, o `Shift+Up` ir `Shift+Down`
slenka po eilutę.

Kol konsolėje veikia programa, ji gauna visus klavišus, taip pat `F1` ir `F10`; iš programos pirmiausia
išeikite jos pačios būdu.

## Komanda lange

Komanda gali veikti atskirame lange šalia skydelių, o ne konsolėje. Pradėkite komandų eilutę
simboliu `&` arba vietoje `Enter` paspauskite `Shift+Enter`.

![Nuotolinis apvalkalas lange pavadinimu ssh backup@files.example.org: serverio pasveikinimas ir komanda df su išvestimi](shots/command-window.svg)

Lange veikianti programa gauna visus klavišus, išskyrus tuos, kurie iškelia kitą langą į priekį. Kai programa
baigiasi, langas pasilaiko išvestį, o jo pavadinime nurodoma, kaip ji baigėsi; `Esc` ar `Enter` langą uždaro.
Uždarius langą, kol programa veikia, programa nutraukiama.

*Įrankiai > Nuotolinis apvalkalas* tokiame lange atveria apvalkalą serveryje, konteineryje ar įrenginyje.

## Vykdyti komandą

*Failas > Vykdyti OS komandą* paprašo komandos eilutėje, kuri dalijasi komandų eilutės istorija.

- *Lange* vykdo ją atskirame lange, o ne konsolėje.
- *Išdidintas* atveria tą langą per visą darbalaukį.
- *Modalus* palieka klaviatūrą tame lange, kol jis uždaromas.

## Komandų istorija

`Alt+F8` arba *Įrankiai > Komandų istorija* išvardija jūsų surinktas komandas, naujausia -- apačioje.

![Langas Komandų istorija: šešios komandos, pirmoji pažymėta kaip išsaugota, ir mygtukai Vykdyti, Įterpti, Keisti, Šalinti ir Atšaukti](shots/command-history.svg)

- *Vykdyti* arba `Enter` vykdo komandą po žymekliu.
- *Įterpti* įrašo ją į komandų eilutę jos nevykdant.
- *Keisti* keičia ją lange; pakeista komanda tampa naujausia.
- *Šalinti* arba `Del` pašalina ją iš istorijos.

Tai, ką renkate sąraše, patenka į eilutę *Filtras* virš jo, o sąraše rodomos tik komandos, kuriose yra tas tekstas,
neatsižvelgiant į raidžių dydį; `Esc` ją išvalo, ir šalia esantis *X* taip pat.

*Įrankiai > Neraiški istorijos paieška*, `Alt+Shift+F8`, su `fzf` ieško čia ir apvalkale surinktų komandų.

## Failų istorijos

`Alt+PgDn` išvardija anksčiau peržiūrėtus failus, o `Alt+PgUp` -- anksčiau redaguotus; meniu *Įrankiai* jie vadinasi
*Failų peržiūros istorija* ir *Failų redagavimo istorija*. *Atverti* iš naujo atveria failą po žymekliu, o *Šalinti įrašą*
pašalina jį iš sąrašo.
