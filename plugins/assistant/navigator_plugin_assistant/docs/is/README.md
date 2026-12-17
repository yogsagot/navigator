# Aðstoð

Viðbótin assistant biður Claude, gervigreindarlíkan Anthropic, að útskýra skrár, að skrifa skeljarskipun fyrir það sem
þú lýsir og að skrifa commit-skilaboð. Hún sendir eitthvað aðeins þegar þú velur eina af skipunum hennar, og á undan
fyrstu beiðni hverrar lotu segir hún hvað hún sendir.

Þú þarft API-lykil frá Anthropic, úr Claude Console (`console.anthropic.com`). Stilltu hann í
`Valkostir > Stillingar > Aðstoð` með *API-lykill...*, eða í umhverfisbreytunni `ANTHROPIC_API_KEY`. Ef
skipanalínutól Anthropic er innskráð (`ant auth login`) er það notað þegar enginn lykill er stilltur. Beiðnirnar eru
gjaldfærðar á reikning lykilsins.

## Skipanir

| Skipun | Hvar | Hvað hún gerir |
|---|---|---|
| *Útskýra þessa skrá* | `Tól > Viðbætur > Aðstoð`, hægrismellivalmynd skráar (undir *Viðbætur*) | Sendir skrána undir bendlinum og opnar útskýringu Claude í skoðaranum: hvað skráin er, hvernig hún er sett saman, hvað stendur upp úr |
| *Taka saman þessa skrá* | Sömu staðir | Kjarni skrárinnar í fáeinum setningum og helstu atriði hennar |
| *Skipun eftir lýsingu...* | `Tól > Viðbætur > Aðstoð` | Spyr hvað skipunin eigi að gera og setur skipunina sem Claude skrifar á skipanalínuna, með athugasemd sem segir hvað hún gerir. **Hún er ekki keyrð**: lestu hana, breyttu henni ef þarf og ýttu sjálf(ur) á `Enter` |
| *Stinga upp á skilaboðum (Aðstoð)...* | `Git`-valmynd Commit-glugga git-viðbótarinnar | Sendir það sem er sviðsett (`git diff --cached`) og setur skilaboðin sem Claude skrifar í skilaboðalínuna. Breyttu þeim áður en þú gerir commit |

Svörin við *Útskýra* og *Taka saman* eru Markdown-síður, geymdar í skyndiminnismöppu Navigator, svo þú getur opnað þær
aftur úr `Skoðunarferill skráa`.

## Hvað er sent

- *Útskýra* og *Taka saman*: heiti skrárinnar og texti hennar. Um skrá sem er stærri en mörkin í stillingunum (256 KiB
  í upphafi) er spurt: þú getur sent fyrsta hluta hennar eða ekkert. Tvíundaskrár eru ekki sendar.
- *Skipun eftir lýsingu*: það sem þú skrifaðir, slóð möppu virka spjaldsins, heiti skeljarinnar þinnar og
  stýrikerfisins þíns. Engin skráaheiti og ekkert innihald skráa.
- *Stinga upp á skilaboðum*: sviðsettu breytingarnar, upp að sömu mörkum.

Fyrsta beiðni hverrar Navigator-lotu spyr áður en sent er og tilgreinir hvað er sent og líkanið. Ekkert er sent þegar
Navigator ræsist, þegar mappa er listuð eða þegar þú skoðar skrá.

Þegar líkanið neitar að svara er þér sagt það. Með Opus og Sonnet fylgir beiðninni varaleið Anthropic á þjóninum: ef
eitt líkan neitar af öryggisástæðum svarar annað sem Anthropic velur í staðinn, innan sömu beiðni.

## Stillingar

`Valkostir > Stillingar > Aðstoð`:

| Stilling | Hvað hún gerir |
|---|---|
| *Líkan* | Claude Opus 5.5 (það öflugasta, í upphafi), Sonnet 5.5 (hraðara, á hálfu verði) eða Haiku 5.5 (það hraðasta og ódýrasta) |
| *Fyrirhöfn* | Hve mikið líkanið hugsar áður en það svarar. *Miðlungs* í upphafi; *Mikil* er hægari og kostar meira, *Lítil* er fljótlegri |
| *Mest sent úr skrá* | Mörkin, í KiB, sem spurt er um skrá fyrir ofan |
| *Spyrja fyrir fyrstu beiðni lotu* | Ef slökkt er á þessu er ekkert spurt nema skrá sé of stór |
| *API-lykill...* | Stillir lykilinn, sem er geymdur í lyklakippu skjáborðsins þegar hakað er við *Vista í lyklakippu*, annars í `navigator.ini` sem venjulegur texti. Tómur lykill fjarlægir hann. Línan við hliðina segir hvaðan lykillinn sem er í notkun kemur |
