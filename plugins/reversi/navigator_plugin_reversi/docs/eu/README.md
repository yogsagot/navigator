# Reversi

Bi alderentzako taula-jokoa, ilunak eta argiak. Jokatu ordenagailuaren aurka, edo beste pertsona baten aurka teklatu
berean. Aukeratu `≡ > Jokoak > Reversi`.

## Arauak

Mugimendu bakoitzak zure koloreko fitxa bat jartzen du lauki huts batean, beste aldearen fitxen lerro zuzen bat
(horizontala, bertikala edo diagonala) haren eta zure beste fitxa baten artean harrapatzeko moduan. Harrapatutako
fitxa oro zure kolorera itzultzen da. Ilunak hasten dira. Mugimendurik ez duen aldeak pasatu egiten du; bi aldeetako
batek ere mugitu ezin duenean, jokoa amaitzen da eta fitxa gehien dituen aldeak irabazten du.

## Jokatzea

Jokatu dezakezun laukiak puntu txiki batez markatuta daude.

| Tekla | Zer egiten duen |
|---|---|
| Geziak | Kurtsorea mugitu |
| `Enter`, `Space` | Kurtsorearen laukian jokatu |
| `Ctrl+Z`, `Alt+Backspace` | Desegin: ordenagailuaren aurka, zure azken mugimendura arte |
| `F2` | Joko berria |
| `F4` | Zure errekorra ordenagailuaren aurka |
| `F5` | Ezarpenak |
| `Esc` | Leihoa itxi |

Lauki batean klik eginez gero, bertan jokatzen da. Alde bakoitzaren fitxak taularen gainean zenbatzen dira. Haren
azpian, leihoak adierazten du noren txanda den, zein laukitan jokatu duen ordenagailuak, noiz pasatzen duen alde batek
eta nork irabazi duen. Ordenagailuaren azken mugimendua beste kolore batean erakusten da.

## Errekorra

Ordenagailuaren aurka irabazi, galdu eta berdindu dituzun jokoak indar bakoitzeko gordetzen dira.

## Ezarpenak

| Aukera | Zer egiten duen |
|---|---|
| Aurkaria | Ordenagailua edo Beste pertsona bat (txandaka jokatzen duzue teklatuan) |
| Indarra | Erraza (mugimendu bat aurrera begiratzen du, eta ez du beti asmatzen), Normala (hiru mugimendu aurrera), Sendoa (mugimendu bakoitzeko segundo bat arte pentsatzen du, iristen den bezain urrun) |
| Zuk jokatzen duzu | Iluna, lehenik hasten dena, edo Argia |

Ados botoiak joko berri bat hasten du. `navigator.ini` fitxategian gordetzen dira, `[plugin_reversi]` atalean.
