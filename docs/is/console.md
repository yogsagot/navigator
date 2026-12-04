# Skipanalínan og skipanagluggi

Undir spjöldunum er skipanalína og á bak við gluggana er stjórnborð: útstöð þar sem skelin þín keyrir.

## Skipanalínan

Allt sem þú slærð inn á meðan spjald hefur lyklaborðið fer á skipanalínuna. `Enter` keyrir það í skelinni, í
möppu virka spjaldsins, og úttakið birtist í stjórnborðinu.

![Skipanalínan með „cat s“ slegið inn og listinn yfir nöfnin tvö sem ljúka því](shots/completion.svg)

| Lykill | Hvað hann gerir |
|---|---|
| `Enter` | Keyra skipunina |
| `Ctrl+Enter` | Setja nafn skrárinnar undir bendlinum á línuna |
| `Ctrl+E`, `Ctrl+X` | Kalla fram fyrri og næstu skipun |
| `Tab` | Ljúka orðinu sem verið er að slá inn, þegar línan hefur texta |
| `Esc` | Hreinsa línuna |

Á meðan línan hefur texta breyta `Left`, `Right`, `Home` og `End` henni. `Enter` á forriti í spjaldi keyrir það.

Eftir skipun lesa spjöldin möppur sínar aftur og virka spjaldið fylgir skelinni ef skipunin skipti um möppu.

## Stjórnborðið

`Ctrl+O` felur gluggana og sýnir stjórnborðið; `Ctrl+O` aftur kemur þeim til baka. Á meðan gluggarnir eru faldir
fara lyklarnir í skelina, eða forritið sem keyrir í henni.

![Stjórnborðið: tvær skipanir slegnar inn við kvaðningu skeljarinnar, ls -l og git status --short, með úttaki þeirra, og skipanalínan neðst](shots/console.svg)

`Shift+PgUp` og `Shift+PgDn` fletta aftur í gegnum það sem stjórnborðið hefur sýnt og `Shift+Up` og `Shift+Down`
fletta um eina línu.

Á meðan forrit keyrir í stjórnborðinu fær það hvern einasta lykil, `F1` og `F10` meðtalda; yfirgefðu forritið
fyrst á þess eigin hátt.

## Skipun í glugga

Skipun getur keyrt í sérstökum glugga, við hlið spjaldanna, í stað stjórnborðsins. Byrjaðu skipanalínuna á
`&`, eða ýttu á `Shift+Enter` í stað `Enter`.

![Fjarskel í glugga með titilinn ssh backup@files.example.org: kveðja netþjónsins og df-skipun með úttaki sínu](shots/command-window.svg)

Forritið í glugganum fær alla lykla nema þá sem koma öðrum glugga fram. Þegar það endar heldur glugginn úttakinu
og titill hans segir hvernig það endaði; `Esc` eða `Enter` lokar honum. Ef glugganum er lokað á meðan
forritið keyrir endar forritið.

*Tól > Fjarskel* opnar skel á netþjóni, í gámi eða á tæki í slíkum glugga.

## Keyra skipun

*Skrá > Keyra kerfisskipun* biður um skipun á línu sem deilir ferli skipanalínunnar.

- *Í glugga* keyrir hana í sérstökum glugga, ekki í stjórnborðinu.
- *Stækkaður* opnar þann glugga yfir allt skjáborðið.
- *Læstur* heldur lyklaborðinu í þeim glugga þar til honum er lokað.

## Skipanaferill

`Alt+F8`, eða *Tól > Skipanaferill*, birtir skipanirnar sem þú hefur slegið inn, þá nýjustu síðast.

![Glugginn Skipanaferill: sex skipanir, sú fyrsta merkt sem geymd, og hnapparnir Keyra, Fjarlægja, Breyta, Drepa og Hætta við](shots/command-history.svg)

- *Keyra*, eða `Enter`, keyrir skipunina undir bendlinum.
- *Fjarlægja* setur hana á skipanalínuna án þess að keyra hana.
- *Breyta* breytir henni í glugga; breytta skipunin verður sú nýjasta.
- *Drepa*, eða `Del`, fjarlægir hana úr ferlinum.

Það sem þú slærð á listann fer í línuna *Sía* fyrir ofan hann og listinn sýnir aðeins skipanirnar sem innihalda textann, án tillits til stafagerðar; `Esc` hreinsar hana og *X* við hlið hennar gerir það líka.

*Tól > Loðin leit í ferli*, `Alt+Shift+F8`, leitar í skipununum sem slegnar voru inn hér og í skelinni með `fzf`.

## Skráaferlar

`Alt+PgDn` birtir skrárnar sem voru skoðaðar áður og `Alt+PgUp` skrárnar sem voru ritaðar áður; þeir heita
*Skoðunarferill skráa* og *Breytingaferill skráa* í valmyndinni *Tól*. *Opna* opnar skrána undir bendlinum aftur og
*Eyða færslu* fjarlægir hana af listanum.
