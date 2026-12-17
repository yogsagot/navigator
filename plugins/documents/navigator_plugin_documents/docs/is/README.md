# Skjöl

Viðbótin documents gerir F3 kleift að lesa bækur, skrifstofuskjöl, vinnubækur, reStructuredText og PDF. Þau opnast í
*Álagningarsýn* skoðarans, uppsett eins og HTML-síða: fyrirsagnir, málsgreinar, listar, töflur teiknaðar með
rammastöfum og tenglar sem hægt er að fylgja. `Shift+F3`, eða `Skoða > Álagningarsýn`, fer aftur í eigin bæti
skrárinnar.

| Skrár | Hvað er sýnt |
|---|---|
| `.epub` | EPUB-bók: titill hennar, síðan hver kafli í lestrarröð |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Word-skjal: fyrirsagnir, tölusettir listar og punktalistar, töflur, feitletrað og skáletrað, tenglar, síðan neðanmálsgreinar og aftanmálsgreinar |
| `.odt`, `.ott` | OpenDocument-texti: fyrirsagnir, listar, töflur, tenglar, síðan athugasemdirnar |
| `.ods`, `.ots` | OpenDocument-töflureiknir: hvert blað sem fyrirsögn og tafla yfir það sem hólf þess sýna, í mesta lagi 2000 raðir og 256 dálkar |
| `.odp`, `.otp` | OpenDocument-kynning: hver glæra sem fyrirsögn og texti hennar |
| `.fb2`, `.fb2.zip` | FictionBook-bók: titill, höfundar, ágrip, síðan kaflar hennar, ljóð og einkunnarorð |
| `.ipynb` | Jupyter-vinnubók: Markdown-hólf hennar, hvert kóðahólf litað eftir tungumáli kjarnans, og það sem hólfið prentaði |
| `.rst`, `.rest` | reStructuredText-síða: hlutar, listar, töflur, orðréttar blokkir og tenglar, lesin af docutils |
| `.pdf` | Texti PDF-skrár, síðu fyrir síðu, lesinn af pypdf. Myndum er sleppt og `F7` finnur ekki texta PDF-skrár, sem er pakkaður inni í skránni |

Það sem ritvinnsluforrit raðar upp – letur, síðuskil, myndir, dálkar – er ekki sýnt; mynd er lýsing hennar innan
hornklofa, þar sem hún hefur lýsingu. Skrá allt að 64 MiB opnast; aðeins texti hennar er lesinn.

Skrá sem er ekki það sem nafnið segir, eða er skemmd, opnast sem síða sem segir hvers vegna. Það sama á við um skjal
sem er dulritað, eða skjal þar sem hlutarnir myndu afpakkast í miklu meira en skráin geymir.

## Stillingar

*Valkostir > Stillingar > Skjöl* segir hvort F3 birtir reStructuredText og PDF sem síðu, og hvaða skráarheiti hvort
tekur, sem grímur aðskildar með `;`. Snið sem slökkt er á opnast sem eigin texti skrárinnar. Breytingarnar gilda frá
næstu skrá sem F3 opnar.
