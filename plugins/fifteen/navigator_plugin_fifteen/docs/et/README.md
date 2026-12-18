# Viieteistkümnemäng

Libistatavate nuppudega pusle: nummerdatud nupud ruudus, kus on üks tühi koht, ja need tuleb tagasi järjekorda
libistada, 1 üles vasakule ja tühi koht alla paremale. Valige `≡ > Mängud > Viieteistkümnemäng`.

## Mängimine

- Nooleklahv libistab tühja koha kõrval oleva nupu sellesse: `Left` liigutab tühjast kohast paremal oleva nupu
  vasakule.
- Klõps ükskõik millisel nupul tühja kohaga samas reas või veerus libistab seda ja nuppe selle ja tühja koha vahel,
  igaüht ühe koha võrra.
- Nupp, mis on juba oma kohal, joonistatakse teist värvi.

Käigud ja aeg on näha laua kohal. Kell hakkab käima esimese käiguga ja seisab, kui olete teises aknas. Iga segamise
saab lahendada.

| Klahv | Mida see teeb |
|---|---|
| `F2` | Uus mäng |
| `F4` | Parimad tulemused |
| `F5` | Seaded |
| `Esc` | Sulgeb akna |

Samad käsud on akna menüüs *Mäng* ja selle paremklõpsu menüüs.

## Parimad tulemused

Iga lauasuuruse kohta hoitakse alles kümme parimat mängu: kõige vähemate käikudega eespool, aeg nende kõrval. Mäng,
mis on loendi jaoks piisavalt hea, küsib teie nime.

## Seaded

Laua suurus: 3 × 3 (kaheksa nuppu), 4 × 4 (klassikaline viisteist), 5 × 5 või 6 × 6. OK alustab sellise lauaga uue
mängu. See hoitakse failis `navigator.ini` võtmena `size` jaotises `[plugin_fifteen]`.
