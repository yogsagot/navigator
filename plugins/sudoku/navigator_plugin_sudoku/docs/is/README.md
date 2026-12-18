# Sudoku

Fylltu út í netið þannig að hver röð, hver dálkur og hver 3 × 3 kassi innihaldi tölustafina 1 til 9, hvern einu
sinni. Veldu `≡ > Leikir > Sudoku`. Hver þraut er búin til ný og hefur nákvæmlega eina lausn.

## Að spila

| Lykill | Hvað hann gerir |
|---|---|
| Örvar | Færa bendilinn (út fyrir brún, hringinn yfir á hina hliðina) |
| `1`–`9` | Slær inn tölustafinn; sami tölustafur aftur hreinsar hann |
| `Del`, `Backspace`, `0` | Hreinsar reitinn |
| `Ins`, `P` | Blýantshamur af eða á: tölustafir verða þá minnispunktar |
| `Alt+1`–`Alt+9` | Minnispunktur, í hvorum hamnum sem er |
| `F3` | Vísbending |
| `F6` | Yfirfara |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Afturkalla / endurtaka |
| `F2` | Ný þraut |
| `F4` | Bestu tímar |
| `F5` | Stillingar |
| `Esc` | Loka glugganum |

Smellur velur reit. Tölustafir þrautarinnar sjálfrar eru feitletraðir og þeim verður ekki breytt. Tölustafur sem
rekst á annan í sinni röð, dálki eða kassa er sýndur rauður, og allir reitir sem geyma tölustafinn við bendilinn eru
merktir.

**Minnispunktar**: litlir tölustafir í reit (allt að þrír sýndir; línan undir netinu telur upp alla minnispunkta
reitsins við bendilinn). Þegar tölustafur er sleginn inn hverfur hann úr minnispunktunum umhverfis.

**Vísbending** fyllir einn reit og segir hvers vegna: eini tölustafurinn sem passar í hann, eða eini staðurinn sem
eftir er fyrir tölustaf í röð hans, dálki eða kassa. **Yfirfara** merkir reitina sem rangt var slegið inn í, fram að
næstu hreyfingu þinni.

## Að snúa aftur að þraut

Lokaðu glugganum, eða hættu í Navigator, með óklárða þraut, og hún kemur aftur eins og þú skildir við hana
(minnispunktar, tími og allt) næst þegar þú opnar Sudoku. `F2` byrjar þess í stað á nýrri.

## Bestu tímar

Tíu bestu tímarnir eru geymdir fyrir hvert erfiðleikastig. Þraut sem leyst er með vísbendingu fer ekki á listann.

## Stillingar

| Erfiðleikastig | Hvað þarf til að leysa hana |
|---|---|
| Létt | Aðeins reitir þar sem einn tölustafur einn passar; minnst 36 tölustafir gefnir |
| Miðlungs | Líka tölustafir sem eiga aðeins einn stað eftir í röð, dálki eða kassa |
| Erfitt | Meira en það: pör, keðjur, eða að prófa tölustaf |

Í lagi býr til nýja þraut. Það er geymt í `navigator.ini` sem `difficulty` undir `[plugin_sudoku]`.
