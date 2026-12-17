# Client de l'API

![Una petició al client de l'API: el mètode i l'URL, l'entorn, les pàgines de la petició i el JSON que ha tornat](shots/api-request.svg)

El client de l'API envia peticions HTTP i mostra el que torna, com fan Postman i Bruno. Desa les peticions com ho fa
Bruno: una **col·lecció** és una carpeta que conté un fitxer `bruno.json`, i cada petició hi és un fitxer de text
`.bru`, de manera que una col·lecció es pot recórrer en un plafó, guardar a git i obrir també amb Bruno.

`Enter` sobre un fitxer `.bru` obre la petició a la seva finestra. *Utilitats > Connectors > Client de l'API* té la
resta:

| Element | Què fa |
|---|---|
| *Nova petició...* | Una petició al directori del plafó, amb el nom que es dona en un quadre. Un directori que no és a cap col·lecció en passa a ser una |
| *Importa cURL...* | Una ordre `curl`, enganxada, oberta com a petició nova |
| *Importa Postman...* | Una col·lecció de Postman (v2.1) convertida en col·lecció en una carpeta nova del directori del plafó |
| *Importa OpenAPI...* | Un document OpenAPI 3 (JSON o YAML) convertit en col·lecció: una petició per operació, una carpeta per etiqueta, un entorn per servidor |
| *Entorns...* | Els entorns de la col·lecció on és el plafó |
| *Historial...* | El que s'ha enviat, el més recent primer |

## La finestra de la petició

La línia de dalt té el mètode, l'URL i *Envia*; la de sota, l'**entorn** del qual s'omplen les `{{variables}}` de
la petició. A sota hi ha les pàgines de la petició:

- *Paràmetres*: la consulta (query). Segueix l'URL, i l'URL la segueix a ella.
- *Capçaleres*: les capçaleres pròpies de la petició. Les de les seves carpetes i de la col·lecció (`folder.bru`,
  `collection.bru`) s'hi afegeixen en enviar-la, i guanyen les de la mateixa petició.
- *Cos*: el seu tipus -- cap, JSON, text, XML, un formulari codificat com a URL o un formulari multipart -- i el seu
  text, a l'editor, o els seus camps. Un camp multipart el valor del qual és `@file(path)` envia aquell fitxer.
- *Autenticació*: cap, *inherit* (la de la carpeta o la de la col·lecció), Basic, Bearer, una clau d'API en una
  capçalera o a la consulta, o les client credentials d'OAuth2, el testimoni de les quals s'obté una vegada i es
  conserva fins que caduca.
- *Variables*: les variables pròpies de la petició.

En una pàgina de línies, `Ins` n'afegeix una, `Enter` l'edita, `Del` la suprimeix i `Space` la canvia entre enviada
i conservada però no enviada, com fan els botons al costat de la llista.

A sota de les pàgines hi ha el que ha tornat: l'estat, el temps que ha trigat i la mida, després el cos -- el JSON
sagnat i acolorit, Markdown i HTML mostrats com els mostra `F3` -- i les capçaleres. Una variable que res no defineix
s'anomena al costat de l'entorn i s'envia tal com està escrita.

| Tecla | Què fa |
|---|---|
| `Ctrl+Enter` | Envia la petició. *Petició > Atura* l'atura |
| `F2` | Desa la petició al seu fitxer `.bru`. Una petició mai desada demana un nom |
| `F3` | El cos de la resposta en una finestra del visualitzador |
| `Shift+F3` | Un cos JSON com l'arbre de dades de `F3` |
| `Shift+F2` | Desa el cos de la resposta en un fitxer |

*Petició > Copia com a cURL* posa la petició al porta-retalls com una ordre `curl`, amb les variables omplertes i
l'autenticació afegida. En desar es conserva el que la finestra no mostra: una col·lecció feta amb Bruno manté els
seus scripts i proves, que el client de l'API no executa.

## Variables i entorns

`{{name}}` a l'URL, en una capçalera, en un camp o al cos s'omple en enviar la petició, a partir del primer d'aquests
llocs que el defineix: les variables pròpies de la petició, les de les seves carpetes (la més propera primer),
l'entorn triat i, finalment, les de la mateixa col·lecció. `{{process.env.NAME}}` llegeix el fitxer `.env` al costat
de `bruno.json` i després l'entorn propi del Navigator.

*Entorns...* llista els entorns de la col·lecció (`environments/NAME.bru`) i les variables de cadascun. Una variable
marcada com a *Secret* guarda el seu valor a l'anell de claus de l'escriptori, mai al fitxer: el fitxer només
l'anomena, de manera que una col·lecció es pot compartir sense les seves contrasenyes ni testimonis. Sense anell de
claus, poseu el valor d'un secret al fitxer `.env` amb el mateix nom.

## Historial

Cada petició enviada es conserva amb el que ha rebut. *Historial...* les llista; el filtre deixa les línies que
contenen el que s'hi escriu. `Enter` obre una petició tal com es va enviar, sense desar, amb la seva resposta a la
vista; `F3` mostra la resposta; `Del` suprimeix l'entrada. *Neteja l'historial*, a la pàgina *Inici* d'*Opcions >
Configuració general*, el buida a cada inici, com fa amb els historials propis del Navigator.

## Als plafons

La columna *Mètode*, marcada a *Configuració de columnes*, mostra el mètode de cada petició al costat del seu nom.
Un clic dret sobre un fitxer `.bru` ofereix *Obre al client de l'API* i *Copia com a cURL*, la petició tal com està
escrita.

## Configuració

*Opcions > Configuració general > Client de l'API* té el temps d'espera, si se segueixen les redireccions i es comproven els
certificats, el cos de resposta més gran que es llegeix, quantes peticions conserva l'historial i si `Enter` sobre
un fitxer `.bru` l'obre aquí. El connector necessita `httpx`; sense ell no s'envia res, i la finestra de la petició
diu què cal instal·lar.
