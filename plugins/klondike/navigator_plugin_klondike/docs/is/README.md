# Klondike-kapall

Kapall fyrir einn leikmann. Veldu `≡ > Leikir > Klondike-kapall`.

## Reglurnar

Stokknum er gefið í sjö dálka og síðasta spilið í hverjum snýr upp; afgangurinn er bunkinn, efst til vinstri. Færa
á öll 52 spilin upp á grunnbunkana fjóra, efst til hægri: hver byrjar á ási og byggist upp í einni sort upp í kóng.

- Í dálkunum fer spil á spil sem er einu hærra og í hinum litnum (rauð 7 á svarta 8). Röð sem er byggð þannig færist
  öll saman.
- Auður dálkur tekur aðeins við kóngi (með öllu sem byggt er á honum).
- Þegar spilin sem snúa upp í dálki eru færð burt snýst spilið undir þeim upp.
- Bunkinn gefur á kastbunkann við hliðina á sér, eitt spil í einu eða þrjú (sjá Stillingar); aðeins efsta spil
  kastbunkans má spila. Þegar bunkinn er tómur tekur hann kastbunkann aftur og gefur á ný.

## Að spila

Með músinni: smelltu á spil til að taka það upp, ásamt spilunum ofan á því; smelltu á bunka til að leggja þau þar.
Smellur á bunkann dregur. Tvísmellur sendir spil á grunnbunkann sinn.

| Lykill | Hvað hann gerir |
|---|---|
| `Left`, `Right` | Færir bendilinn milli bunka |
| `1`–`7` | Fer í þann dálk |
| `Up`, `Down` | Í dálki, spilið sem á að taka upp (og með því þau sem eru fyrir neðan það) |
| `Enter` | Tekur upp, eða leggur á bunkann við bendilinn |
| `Esc` | Skilar því sem var tekið upp (ef ekkert er tekið upp: lokar glugganum) |
| `Space` | Dregur úr bunkanum |
| `F`, `Ins` | Sendir spilið við bendilinn á grunnbunkann sinn |
| `Ctrl+Z`, `Alt+Backspace` | Afturkalla |
| `F3` | Leggja upp afganginn: þegar öll spil snúa upp fer allt sem eftir er upp af sjálfu sér |
| `F2` | Ný gjöf |
| `F4` | Úrslitin |
| `F5` | Stillingar |

Það sem þú tókst upp er sýnt í gulu. Spilin sem snúa niður í dálki eru brotin saman í eitt spil með fjölda þeirra á.
Leikirnir og tíminn sjást fyrir ofan borðið; klukkan fer af stað við fyrsta leikinn þinn og stöðvast á meðan þú ert í
öðrum glugga.

## Úrslit

Fyrir hvora leið til að draga: gjafirnar sem voru spilaðar og unnar, fljótlegasti sigurinn og sigurinn í fæstum
leikjum. Gjöf telst spiluð um leið og þú hefur leikið í henni.

## Stillingar

Draga eitt spil í einu, eða þrjú (erfiðara). Í lagi gefur aftur. Þetta er geymt í `navigator.ini` sem `draw` undir
`[plugin_klondike]`.
