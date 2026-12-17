# Dokumentet

Shtojca documents i lejon F3 të lexojë libra, dokumente zyre, fletore, reStructuredText dhe PDF. Ato hapen në shikues te *Pamja e shënimit*, të shtruara ashtu si një faqe HTML: tituj, paragrafë, lista, tabela të vizatuara me shenja kornize dhe lidhje që mund t'i ndiqni. `Shift+F3`, ose `Shiko > Pamja e shënimit`, kthehet te bajtet e vetë skedarit.

| Skedarët | Çfarë shfaqet |
|---|---|
| `.epub` | Një libër EPUB: titulli i tij, pastaj çdo kapitull sipas radhës së leximit |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Një dokument Word: tituj, lista me numra dhe me pika, tabela, të trasha dhe të pjerrëta, lidhje, pastaj fusnotat dhe shënimet në fund |
| `.odt`, `.ott` | Një tekst OpenDocument: tituj, lista, tabela, lidhje, pastaj shënimet |
| `.ods`, `.ots` | Një fletë llogaritëse OpenDocument: çdo fletë një titull dhe një tabelë e asaj që tregojnë qelizat e saj, jo më shumë se 2000 rreshta dhe 256 shtylla |
| `.odp`, `.otp` | Një prezantim OpenDocument: çdo diapozitiv një titull dhe teksti i tij |
| `.fb2`, `.fb2.zip` | Një libër FictionBook: titulli, autorët, përmbledhja, pastaj kapitujt, poezitë dhe epigrafet e tij |
| `.ipynb` | Një fletore Jupyter: qelizat e saj Markdown, çdo qelizë kodi e ngjyrosur sipas gjuhës së kernelit, dhe ajo që shtypi qeliza |
| `.rst`, `.rest` | Një faqe reStructuredText: seksione, lista, tabela, blloqe teksti të mirëfilltë dhe lidhje, e lexuar nga docutils |
| `.pdf` | Teksti i një PDF-je, faqe pas faqeje, i lexuar nga pypdf. Figurat lihen jashtë, dhe `F7` nuk e gjen tekstin e një PDF-je, i cili është i paketuar brenda skedarit |

Ajo që shtron një përpunues teksti – shkronjat, ndërprerjet e faqeve, figurat, shtyllat – nuk shfaqet; një figurë është përshkrimi i saj në kllapa katrore, kur ka një të tillë. Hapet një skedar deri në 64 MiB; lexohet vetëm teksti i tij.

Një skedar që nuk është ajo që thotë emri i tij, ose që është i dëmtuar, hapet si një faqe që thotë pse. Po ashtu edhe një dokument që është i fshehtëzuar, ose një dokument pjesët e të cilit do të shpaketoheshin në shumë më tepër se sa mban skedari.

## Cilësimet

*Opsione > Cilësimet > Dokumentet* tregon nëse F3 e shfaq reStructuredText-in dhe PDF-në, dhe cilët emra skedarësh merr secili, si maska të ndara me `;`. Një format i fikur hapet si teksti i vetë skedarit. Ndryshimet vlejnë nga skedari i ardhshëm që hap F3.
