# Klondike pasjanss

Kaardimäng ühele mängijale. Valige `≡ > Mängud > Klondike pasjanss`.

## Reeglid

Kaardipakk jagatakse seitsmeks veeruks, iga veeru viimane kaart avatud; ülejäänud kaardid on pakk, üleval vasakul.
Viige kõik 52 kaarti nelja alusele, üleval paremal: igaüks algab ässaga ja ehitatakse ühes mastis kasvavalt kuningani.

- Veergudes käib kaart ühe võrra kõrgemale teist värvi kaardile (punane 7 mustale 8-le). Nii ehitatud rida liigub
  koos.
- Tühja veergu sobib ainult kuningas (koos sellega, mis tema peale on ehitatud).
- Kui veeru avatud kaardid ära viiakse, pööratakse nende all olev kaart avatuks.
- Pakk jagab kõrval olevale kõrvalpakile ühe või kolm kaarti korraga (vt Seaded); mängida saab ainult kõrvalpaki
  pealmist kaarti. Kui pakk on tühi, võtab see kõrvalpaki tagasi ja jagab uuesti.

## Mängimine

Hiirega: klõpsake kaardil, et see koos tema peal olevate kaartidega üles võtta; klõpsake hunnikul, et need sinna
panna. Klõps pakil võtab kaardi. Topeltklõps saadab kaardi tema alusele.

| Klahv | Mida see teeb |
|---|---|
| `Left`, `Right` | Liigutab kursorit hunnikult hunnikule |
| `1`–`7` | Läheb sellele veerule |
| `Up`, `Down` | Veerus kaart, mis üles võetakse (ja koos sellega need, mis on selle all) |
| `Enter` | Võtab üles või paneb kursori hunnikule |
| `Esc` | Paneb üles võetu tagasi (kui midagi pole üles võetud: sulgeb akna) |
| `Space` | Võtab pakist |
| `F`, `Ins` | Saadab kursori all oleva kaardi tema alusele |
| `Ctrl+Z`, `Alt+Backspace` | Võta tagasi |
| `F3` | Paiguta ülejäänud: kui kõik kaardid on avatud, läheb kõik ülejäänu ise alustele |
| `F2` | Uus jagamine |
| `F4` | Tulemused |
| `F5` | Seaded |

Üles võetu on näidatud kollasena. Veeru kinnised kaardid on kokku volditud üheks kaardiks, millel on nende arv. Käigud
ja aeg on näha laua kohal; kell hakkab käima teie esimese käiguga ja seisab, kui olete teises aknas.

## Tulemused

Iga kaartide võtmise viisi kohta: mängitud ja võidetud jagamised, kiireim võit ja kõige vähemate käikudega võit.
Jagamine loetakse mängituks, kui olete selles teinud ühe käigu.

## Seaded

*Võta*: *Üks kaart korraga* või *Kolm kaarti korraga (raskem)*. OK jagab uuesti. See hoitakse failis `navigator.ini`
võtmena `draw` jaotises `[plugin_klondike]`.
