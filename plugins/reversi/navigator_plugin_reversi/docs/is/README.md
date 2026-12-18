# Reversi

Borðspil fyrir tvö lið, dökkt og ljóst. Spilaðu gegn tölvunni, eða gegn annarri manneskju við sama lyklaborð. Veldu
`≡ > Leikir > Reversi`.

## Reglurnar

Hver leikur leggur skífu í þínum lit á auðan reit þannig að hún króar af beina línu (lárétta, lóðrétta eða á ská) af
skífum hins liðsins á milli sín og annarrar skífu frá þér. Hverri skífu sem er króuð af er snúið yfir í þinn lit.
Dökkt á fyrsta leik. Lið sem á engan leik segir pass; þegar hvorugt liðið getur leikið er leiknum lokið og liðið með
fleiri skífur vinnur.

## Að spila

Reitirnir þar sem þú getur leikið eru merktir með litlum punkti.

| Lykill | Hvað hann gerir |
|---|---|
| Örvar | Færa bendilinn |
| `Enter`, `Space` | Leikur á reit bendilsins |
| `Ctrl+Z`, `Alt+Backspace` | Afturkalla: gegn tölvunni, aftur að síðasta leik þínum |
| `F2` | Nýr leikur |
| `F4` | Árangur þinn gegn tölvunni |
| `F5` | Stillingar |
| `Esc` | Loka glugganum |

Smellur á reit leikur þar. Skífur hvors liðs eru taldar fyrir ofan borðið. Fyrir neðan það segir glugginn hver á
leik, á hvaða reit tölvan lék, hvenær lið segir pass og hver vann. Síðasti leikur tölvunnar er sýndur á öðrum lit.

## Úrslit

Leikirnir sem þú hefur unnið, tapað og gert jafntefli í gegn tölvunni eru geymdir fyrir hvern styrk.

## Stillingar

| Valkostur | Hvað hann gerir |
|---|---|
| Andstæðingur | Tölvan, eða önnur manneskja (þið skiptist á við lyklaborðið) |
| Styrkur | Létt (sér einn leik fram í tímann og hefur ekki alltaf rétt fyrir sér), Venjulegt (þrjá leiki fram), Sterkt (hugsar allt að sekúndu í hverjum leik, eins langt fram og það nær) |
| Þú spilar | Dökkt, sem á fyrsta leik, eða Ljóst |

Í lagi byrjar nýjan leik. Þær eru geymdar í `navigator.ini` undir `[plugin_reversi]`.
