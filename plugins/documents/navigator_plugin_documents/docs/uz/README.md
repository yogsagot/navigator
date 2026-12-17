# Hujjatlar

Hujjatlar plagini F3 ga kitoblar, ofis hujjatlari, daftarlar (notebook), reStructuredText va PDF ni oʻqish imkonini
beradi. Ular koʻruvchining *Markup koʻrinishi* rejimida HTML sahifa kabi joylashtirilib ochiladi: sarlavhalar,
xatboshilar, roʻyxatlar, ramka belgilari bilan chizilgan jadvallar va oʻtish mumkin boʻlgan havolalar. `Shift+F3` yoki
`Koʻrish > Markup koʻrinishi` faylning oʻz baytlariga qaytaradi.

| Fayllar | Nima koʻrsatiladi |
|---|---|
| `.epub` | EPUB kitob: uning nomi, soʻng oʻqish tartibida har bir bob |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Word hujjati: sarlavhalar, raqamli va nuqtali roʻyxatlar, jadvallar, qalin va kursiv matn, havolalar, soʻng sahifa osti va oxirgi izohlar |
| `.odt`, `.ott` | OpenDocument matni: sarlavhalar, roʻyxatlar, jadvallar, havolalar, soʻng izohlar |
| `.ods`, `.ots` | OpenDocument elektron jadvali: har bir varaq sarlavha va uning kataklari koʻrsatadigan narsalar jadvali sifatida, koʻpi bilan 2000 qator va 256 ustun |
| `.odp`, `.otp` | OpenDocument taqdimoti: har bir slayd sarlavha va uning matni sifatida |
| `.fb2`, `.fb2.zip` | FictionBook kitob: nomi, mualliflari, annotatsiyasi, soʻng boblari, sheʼrlari va epigraflari |
| `.ipynb` | Jupyter daftari: uning Markdown kataklari, yadro tilida ranglangan har bir kod katagi va katak chiqargan natija |
| `.rst`, `.rest` | reStructuredText sahifasi: boʻlimlar, roʻyxatlar, jadvallar, aynan bloklar va havolalar, docutils bilan oʻqiladi |
| `.pdf` | PDF matni, sahifama-sahifa, pypdf bilan oʻqiladi. Rasmlar tashlab ketiladi va `F7` fayl ichiga joylangan PDF matnini topmaydi |

Matn protsessori joylashtiradigan narsalar — shriftlar, sahifa uzilishlari, rasmlar, ustunlar — koʻrsatilmaydi; rasm,
agar tavsifi boʻlsa, kvadrat qavs ichidagi tavsifi bilan koʻrsatiladi. 64 MiB gacha boʻlgan fayl ochiladi; faqat uning
matni oʻqiladi.

Nomi aytgan narsa boʻlmagan yoki shikastlangan fayl sababini aytadigan sahifa sifatida ochiladi. Shifrlangan hujjat
yoki qismlari faylda boridan ancha koʻp hajmga ochiladigan hujjat ham shunday ochiladi.

## Sozlamalar

*Parametrlar > Sozlamalar > Hujjatlar* F3 reStructuredText va PDF ni koʻrsatish-koʻrsatmasligini va ularning har biri
qaysi fayl nomlarini olishini `;` bilan ajratilgan niqoblar sifatida belgilaydi. Oʻchirilgan format faylning oʻz matni
sifatida ochiladi. Oʻzgarishlar F3 ochadigan keyingi fayldan kuchga kiradi.
