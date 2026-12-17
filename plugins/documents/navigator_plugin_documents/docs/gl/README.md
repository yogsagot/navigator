# Documentos

O complemento documents permite que F3 lea libros, documentos ofimáticos, cadernos, reStructuredText e PDF. Ábrense na
*Vista de marcado* do visor, dispostos como unha páxina HTML: títulos, parágrafos, listas, táboas debuxadas con
caracteres de caixa e ligazóns que se poden seguir. `Shift+F3`, ou `Ver > Vista de marcado`, volve aos bytes do propio
ficheiro.

| Ficheiros | Que se mostra |
|---|---|
| `.epub` | Un libro EPUB: o seu título e despois cada capítulo na orde de lectura |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Un documento de Word: títulos, listas numeradas e con viñetas, táboas, negra e cursiva, ligazóns e despois as notas ao pé e as notas finais |
| `.odt`, `.ott` | Un texto OpenDocument: títulos, listas, táboas, ligazóns e despois as notas |
| `.ods`, `.ots` | Unha folla de cálculo OpenDocument: cada folla, un título e unha táboa do que mostran as súas celas, como máximo 2000 filas e 256 columnas |
| `.odp`, `.otp` | Unha presentación OpenDocument: cada diapositiva, un título e o seu texto |
| `.fb2`, `.fb2.zip` | Un libro FictionBook: título, autores, resumo e despois os seus capítulos, poemas e epígrafes |
| `.ipynb` | Un caderno Jupyter: as súas celas Markdown, cada cela de código coloreada na linguaxe do núcleo, e o que imprimiu a cela |
| `.rst`, `.rest` | Unha páxina reStructuredText: seccións, listas, táboas, bloques literais e ligazóns, lida por docutils |
| `.pdf` | O texto dun PDF, páxina a páxina, lido por pypdf. As imaxes quedan fóra, e `F7` non atopa o texto dun PDF, que vai empaquetado dentro do ficheiro |

O que dispón un procesador de textos (tipos de letra, saltos de páxina, imaxes, columnas) non se mostra; unha imaxe
é a súa descrición entre corchetes, cando a ten. Ábrese un ficheiro de ata 64 MiB; só se le o seu texto.

Un ficheiro que non é o que di o seu nome, ou que está danado, ábrese como unha páxina que explica por que. O mesmo
pasa cun documento cifrado, ou cun documento cuxas partes se desempaquetarían en moito máis do que contén o ficheiro.

## Configuración

*Opcións > Configuración xeral > Documentos* indica se F3 representa reStructuredText e PDF, e que nomes de ficheiro
toma cada un, como máscaras separadas por `;`. Un formato desactivado ábrese como o propio texto do ficheiro. Os
cambios valen desde o seguinte ficheiro que abra F3.
