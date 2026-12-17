# Documentos

O plugin documents permite que o F3 leia livros, documentos de escritório, notebooks, reStructuredText e PDF. Eles
abrem na *Visão renderizada* do visualizador, dispostos como uma página HTML: títulos, parágrafos, listas, tabelas
desenhadas com caracteres de moldura e links que você pode seguir. `Shift+F3`, ou `Visualizar > Visão renderizada`,
volta aos próprios bytes do arquivo.

| Arquivos | O que é mostrado |
|---|---|
| `.epub` | Um livro EPUB: o seu título, depois cada capítulo na ordem de leitura |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Um documento do Word: títulos, listas numeradas e com marcadores, tabelas, negrito e itálico, links, depois as notas de rodapé e as notas de fim |
| `.odt`, `.ott` | Um texto OpenDocument: títulos, listas, tabelas, links, depois as notas |
| `.ods`, `.ots` | Uma planilha OpenDocument: cada folha um título e uma tabela do que as suas células mostram, no máximo 2000 linhas e 256 colunas |
| `.odp`, `.otp` | Uma apresentação OpenDocument: cada slide um título e o seu texto |
| `.fb2`, `.fb2.zip` | Um livro FictionBook: título, autores, anotação, depois os seus capítulos, poemas e epígrafes |
| `.ipynb` | Um notebook Jupyter: as suas células Markdown, cada célula de código colorida na linguagem do kernel, e o que a célula imprimiu |
| `.rst`, `.rest` | Uma página reStructuredText: seções, listas, tabelas, blocos literais e links, lidos pelo docutils |
| `.pdf` | O texto de um PDF, página por página, lido pelo pypdf. As imagens ficam de fora, e o `F7` não encontra o texto de um PDF, que está compactado dentro do arquivo |

O que um processador de texto diagrama — fontes, quebras de página, imagens, colunas — não é mostrado; uma imagem é a
sua descrição entre colchetes, quando tem uma. Um arquivo de até 64 MiB abre; só o seu texto é lido.

Um arquivo que não é o que o seu nome diz, ou que está danificado, abre como uma página que diz por quê. O mesmo vale
para um documento criptografado, ou para um cujas partes se descompactariam em muito mais do que o arquivo contém.

## Configurações

*Opções > Configurações > Documentos* diz se o F3 renderiza reStructuredText e PDF, e quais nomes de arquivo cada um
assume, como máscaras separadas por `;`. Um formato desligado abre como o próprio texto do arquivo. As alterações valem
a partir do próximo arquivo que o F3 abrir.
