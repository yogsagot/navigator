# Documenti

Il plugin documents permette a F3 di leggere libri, documenti d'ufficio, notebook, reStructuredText e PDF. Si aprono
nella *Vista markup* del visore, impaginati come una pagina HTML: titoli, paragrafi, elenchi, tabelle disegnate con
caratteri di riquadro e collegamenti che si possono seguire. `Shift+F3`, o `Visualizza > Vista markup`, torna ai byte
del file stesso.

| File | Che cosa viene mostrato |
|---|---|
| `.epub` | Un libro EPUB: il titolo, poi ogni capitolo in ordine di lettura |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Un documento Word: titoli, elenchi numerati e puntati, tabelle, grassetto e corsivo, collegamenti, poi le note a piè di pagina e le note di chiusura |
| `.odt`, `.ott` | Un testo OpenDocument: titoli, elenchi, tabelle, collegamenti, poi le note |
| `.ods`, `.ots` | Un foglio di calcolo OpenDocument: ogni foglio diventa un titolo e una tabella di ciò che mostrano le sue celle, al massimo 2000 righe e 256 colonne |
| `.odp`, `.otp` | Una presentazione OpenDocument: ogni diapositiva diventa un titolo e il suo testo |
| `.fb2`, `.fb2.zip` | Un libro FictionBook: titolo, autori, annotazione, poi i suoi capitoli, poesie ed epigrafi |
| `.ipynb` | Un notebook Jupyter: le sue celle Markdown, ogni cella di codice colorata nel linguaggio del kernel, e ciò che la cella ha stampato |
| `.rst`, `.rest` | Una pagina reStructuredText: sezioni, elenchi, tabelle, blocchi letterali e collegamenti, letta da docutils |
| `.pdf` | Il testo di un PDF, pagina per pagina, letto da pypdf. Le immagini sono escluse, e `F7` non trova il testo di un PDF, che è compresso all'interno del file |

Ciò che un elaboratore di testi impagina — caratteri, interruzioni di pagina, immagini, colonne — non viene mostrato;
un'immagine diventa la sua descrizione tra parentesi quadre, quando ne ha una. Si apre un file fino a 64 MiB; se ne
legge solo il testo.

Un file che non è ciò che dice il suo nome, o che è danneggiato, si apre come una pagina che ne spiega il motivo. Lo
stesso vale per un documento cifrato, o per uno le cui parti si decomprimerebbero in molto più di quanto il file
contenga.

## Impostazioni

*Opzioni > Impostazioni > Documenti* stabilisce se F3 rappresenta reStructuredText e PDF, e quali nomi di file
prende ciascuno, come maschere separate da `;`. Un formato disattivato si apre come il testo del file stesso. Le
modifiche valgono dal file successivo che F3 apre.
