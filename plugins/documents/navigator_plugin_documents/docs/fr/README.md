# Documents

Le plugin documents permet à F3 de lire des livres, des documents bureautiques, des notebooks, du reStructuredText et
des PDF. Ils s'ouvrent dans la *Vue mise en forme* de la visionneuse, composés comme une page HTML : titres,
paragraphes, listes, tableaux dessinés en caractères de cadre, et liens que vous pouvez suivre. `Shift+F3`, ou
`Voir > Vue mise en forme`, revient aux octets mêmes du fichier.

| Fichiers | Ce qui est affiché |
|---|---|
| `.epub` | Un livre EPUB : son titre, puis chaque chapitre dans l'ordre de lecture |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Un document Word : titres, listes numérotées et à puces, tableaux, gras et italique, liens, puis les notes de bas de page et les notes de fin |
| `.odt`, `.ott` | Un texte OpenDocument : titres, listes, tableaux, liens, puis les notes |
| `.ods`, `.ots` | Un classeur OpenDocument : chaque feuille sous forme d'un titre et d'un tableau de ce qu'affichent ses cellules, au plus 2000 lignes et 256 colonnes |
| `.odp`, `.otp` | Une présentation OpenDocument : chaque diapositive sous forme d'un titre et de son texte |
| `.fb2`, `.fb2.zip` | Un livre FictionBook : titre, auteurs, résumé, puis ses chapitres, poèmes et épigraphes |
| `.ipynb` | Un notebook Jupyter : ses cellules Markdown, chaque cellule de code colorée dans le langage du noyau, et ce que la cellule a affiché |
| `.rst`, `.rest` | Une page reStructuredText : sections, listes, tableaux, blocs littéraux et liens, lus par docutils |
| `.pdf` | Le texte d'un PDF, page par page, lu par pypdf. Les images sont omises, et `F7` ne trouve pas le texte d'un PDF, qui est compacté à l'intérieur du fichier |

Ce que met en page un traitement de texte — polices, sauts de page, images, colonnes — n'est pas affiché ; une image
devient sa description entre crochets, quand elle en a une. Un fichier de 64 MiB au plus s'ouvre ; seul son texte est
lu.

Un fichier qui n'est pas ce que dit son nom, ou qui est endommagé, s'ouvre comme une page qui en donne la raison. De
même pour un document chiffré, ou pour un document dont les parties se décompresseraient en bien plus que ce que
contient le fichier.

## Réglages

*Options > Réglages > Documents* indique si F3 affiche en rendu le reStructuredText et le PDF, et quels noms de fichier
chacun prend, sous forme de masques séparés par `;`. Un format désactivé s'ouvre comme le texte même du fichier. Les
modifications valent à partir du prochain fichier que F3 ouvre.
