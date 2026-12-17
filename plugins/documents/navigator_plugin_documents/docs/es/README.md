# Documentos

El complemento documents permite que F3 lea libros, documentos ofimáticos, cuadernos, reStructuredText y PDF. Se abren
en la *Vista de marcado* del visor, compuestos como una página HTML: encabezados, párrafos, listas, tablas dibujadas con
caracteres de recuadro y enlaces que puede seguir. `Shift+F3`, o `Ver > Vista de marcado`, vuelve a los bytes propios
del archivo.

| Archivos | Qué se muestra |
|---|---|
| `.epub` | Un libro EPUB: su título y después cada capítulo en orden de lectura |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Un documento de Word: encabezados, listas numeradas y con viñetas, tablas, negrita y cursiva, enlaces, y después las notas al pie y las notas finales |
| `.odt`, `.ott` | Un texto OpenDocument: encabezados, listas, tablas, enlaces, y después las notas |
| `.ods`, `.ots` | Una hoja de cálculo OpenDocument: cada hoja, un encabezado y una tabla con lo que muestran sus celdas, como máximo 2000 filas y 256 columnas |
| `.odp`, `.otp` | Una presentación OpenDocument: cada diapositiva, un encabezado y su texto |
| `.fb2`, `.fb2.zip` | Un libro FictionBook: título, autores, anotación, y después sus capítulos, poemas y epígrafes |
| `.ipynb` | Un cuaderno de Jupyter: sus celdas Markdown, cada celda de código coloreada en el lenguaje del kernel, y lo que imprimió la celda |
| `.rst`, `.rest` | Una página reStructuredText: secciones, listas, tablas, bloques literales y enlaces, leída por docutils |
| `.pdf` | El texto de un PDF, página a página, leído por pypdf. Las imágenes se omiten, y `F7` no encuentra el texto de un PDF, que va empaquetado dentro del archivo |

Lo que maqueta un procesador de textos —tipos de letra, saltos de página, imágenes, columnas— no se muestra; una imagen
aparece como su descripción entre corchetes, cuando la tiene. Se abre un archivo de hasta 64 MiB; solo se lee su texto.

Un archivo que no es lo que dice su nombre, o que está dañado, se abre como una página que explica por qué. Lo mismo
ocurre con un documento cifrado, o con uno cuyas partes se descomprimirían en mucho más de lo que contiene el archivo.

## Ajustes

*Opciones > Ajustes > Documentos* indica si F3 representa reStructuredText y PDF, y qué nombres de archivo toma cada
uno, como máscaras separadas por `;`. Un formato desactivado se abre como el texto propio del archivo. Los cambios rigen
a partir del siguiente archivo que abra F3.
