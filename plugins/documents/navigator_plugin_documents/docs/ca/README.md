# Documents

El connector documents permet que F3 llegeixi llibres, documents d'ofimàtica, quaderns, reStructuredText i PDF.
S'obren a la *Vista de marcatge* del visualitzador, disposats com ho està una pàgina HTML: encapçalaments, paràgrafs,
llistes, taules dibuixades amb caràcters de quadre i enllaços que podeu seguir.
`Shift+F3`, o `Visualitza > Vista de marcatge`, torna als bytes propis del fitxer.

| Fitxers | Què es mostra |
|---|---|
| `.epub` | Un llibre EPUB: el títol i després cada capítol en ordre de lectura |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Un document de Word: encapçalaments, llistes numerades i amb vinyetes, taules, negreta i cursiva, enllaços, i després les notes al peu i les notes finals |
| `.odt`, `.ott` | Un text OpenDocument: encapçalaments, llistes, taules, enllaços, i després les notes |
| `.ods`, `.ots` | Un full de càlcul OpenDocument: cada full, un encapçalament i una taula del que mostren les seves cel·les, com a màxim 2000 files i 256 columnes |
| `.odp`, `.otp` | Una presentació OpenDocument: cada diapositiva, un encapçalament i el seu text |
| `.fb2`, `.fb2.zip` | Un llibre FictionBook: títol, autors, anotació, i després els capítols, poemes i epígrafs |
| `.ipynb` | Un quadern de Jupyter: les cel·les de Markdown, cada cel·la de codi acolorida en el llenguatge del nucli, i el que la cel·la ha imprès |
| `.rst`, `.rest` | Una pàgina reStructuredText: seccions, llistes, taules, blocs literals i enllaços, llegits per docutils |
| `.pdf` | El text d'un PDF, pàgina per pàgina, llegit per pypdf. Les imatges no hi surten, i `F7` no troba el text d'un PDF, que està empaquetat dins del fitxer |

El que disposa un processador de textos —tipus de lletra, salts de pàgina, imatges, columnes— no es mostra; una imatge
és la seva descripció entre claudàtors, si en té. S'obre un fitxer de fins a 64 MiB; només se'n llegeix el text.

Un fitxer que no és el que diu el seu nom, o que està malmès, s'obre com una pàgina que en diu el motiu. El mateix fa
un document que està xifrat, o un les parts del qual es desempaquetarien en molt més del que conté el fitxer.

## Configuració

*Opcions > Configuració general > Documents* indica si F3 renderitza reStructuredText i PDF, i quins noms de fitxer
pren cadascun, com a màscares separades per `;`. Un format desactivat s'obre com el text propi del fitxer. Els canvis
valen a partir del següent fitxer que obri F3.
