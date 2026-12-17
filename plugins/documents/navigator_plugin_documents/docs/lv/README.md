# Dokumenti

Dokumentu spraudnis ļauj F3 lasīt grāmatas, biroja dokumentus, piezīmju burtnīcas, reStructuredText un PDF. Tie
atveras skatītāja režīmā *Atveidot marķējumu*, izkārtoti tā, kā HTML lapa: virsraksti, rindkopas, saraksti, ar rāmja
rakstzīmēm zīmētas tabulas un saites, pa kurām var pāriet. `Shift+F3` jeb `Skatīt > Atveidot marķējumu` atgriežas pie
paša faila baitiem.

| Faili | Kas tiek rādīts |
|---|---|
| `.epub` | EPUB grāmata: tās nosaukums, tad visas nodaļas lasīšanas secībā |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Word dokuments: virsraksti, numurēti un aizzīmju saraksti, tabulas, treknraksts un slīpraksts, saites, tad zemsvītras un beigu piezīmes |
| `.odt`, `.ott` | OpenDocument teksts: virsraksti, saraksti, tabulas, saites, tad piezīmes |
| `.ods`, `.ots` | OpenDocument izklājlapa: katra lapa kā virsraksts un tabula ar to, ko rāda tās šūnas, ne vairāk kā 2000 rindu un 256 kolonnas |
| `.odp`, `.otp` | OpenDocument prezentācija: katrs slaids kā virsraksts un tā teksts |
| `.fb2`, `.fb2.zip` | FictionBook grāmata: nosaukums, autori, anotācija, tad tās nodaļas, dzejoļi un epigrāfi |
| `.ipynb` | Jupyter piezīmju burtnīca: tās Markdown šūnas, katra koda šūna, iekrāsota kodola valodā, un tas, ko šūna izdrukāja |
| `.rst`, `.rest` | reStructuredText lapa: sadaļas, saraksti, tabulas, literāļu bloki un saites, nolasīti ar docutils |
| `.pdf` | PDF teksts, lapu pa lapai, nolasīts ar pypdf. Attēli tiek izlaisti, un `F7` neatrod PDF tekstu, kas ir saspiests faila iekšpusē |

Tas, ko izkārto teksta redaktors, – fonti, lapu pārtraukumi, attēli, kolonnas – netiek rādīts; attēls ir tā apraksts
kvadrātiekavās, ja tam tāds ir. Atveras fails līdz 64 MiB; tiek nolasīts tikai tā teksts.

Fails, kas nav tas, ko saka tā nosaukums, vai ir bojāts, atveras kā lapa, kas paskaidro iemeslu. Tāpat atveras šifrēts
dokuments vai tāds, kura daļas, atpakotas, aizņemtu daudz vairāk, nekā fails satur.

## Uzstādījumi

*Iestatījumi > Uzstādījumi > Dokumenti* nosaka, vai F3 atveido reStructuredText un PDF un kādus failu nosaukumus katrs
ņem, kā maskas, atdalītas ar `;`. Izslēgts formāts atveras kā paša faila teksts. Izmaiņas stājas spēkā ar nākamo failu,
ko F3 atver.
