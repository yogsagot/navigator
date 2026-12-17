# Documente

Pluginul documents îi permite lui F3 să citească cărți, documente de birou, notebook-uri, reStructuredText și PDF.
Acestea se deschid în *Vedere markup* a vizualizatorului, așezate cum este o pagină HTML: titluri, paragrafe, liste,
tabele desenate cu caractere de chenar și legături pe care le puteți urma.
`Shift+F3`, sau `Vizualizare > Vedere markup`, revine la octeții proprii ai fișierului.

| Fișiere | Ce se afișează |
|---|---|
| `.epub` | O carte EPUB: titlul ei, apoi fiecare capitol în ordinea de citire |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Un document Word: titluri, liste numerotate și cu marcatori, tabele, aldin și cursiv, legături, apoi notele de subsol și notele de final |
| `.odt`, `.ott` | Un text OpenDocument: titluri, liste, tabele, legături, apoi notele |
| `.ods`, `.ots` | O foaie de calcul OpenDocument: fiecare foaie un titlu și un tabel cu ce arată celulele ei, cel mult 2000 de rânduri și 256 de coloane |
| `.odp`, `.otp` | O prezentare OpenDocument: fiecare diapozitiv un titlu și textul lui |
| `.fb2`, `.fb2.zip` | O carte FictionBook: titlu, autori, adnotare, apoi capitolele, poeziile și epigrafele ei |
| `.ipynb` | Un notebook Jupyter: celulele lui Markdown, fiecare celulă de cod colorată în limbajul kernelului și ce a tipărit celula |
| `.rst`, `.rest` | O pagină reStructuredText: secțiuni, liste, tabele, blocuri literale și legături, citite de docutils |
| `.pdf` | Textul unui PDF, pagină cu pagină, citit de pypdf. Imaginile sunt omise, iar `F7` nu găsește textul unui PDF, care este împachetat în fișier |

Ce așază un procesor de text – fonturi, sfârșituri de pagină, imagini, coloane – nu se afișează; o imagine este
descrierea ei între paranteze drepte, acolo unde are una. Se deschide un fișier de până la 64 MiB; doar textul lui
este citit.

Un fișier care nu este ce spune numele lui, sau care este deteriorat, se deschide ca o pagină care spune de ce. La fel
un document criptat, sau unul ale cărui părți s-ar despacheta în mult mai mult decât conține fișierul.

## Setări

*Opțiuni > Setări > Documente* spune dacă F3 randează reStructuredText și PDF și ce nume de fișiere ia fiecare, ca
măști separate prin `;`. Un format dezactivat se deschide ca textul propriu al fișierului. Modificările se aplică de
la următorul fișier pe care îl deschide F3.
