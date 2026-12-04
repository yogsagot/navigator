# Sozlamalar

*Parametrlar > Sozlamalar* barcha sozlamalarni oʻn besh sahifada jamlaydi. `Ctrl+PgUp` va `Ctrl+PgDn` sahifalarni
almashtiradi; *Parametrlar > Konfiguratsiya* va *Parametrlar > Fayl menejeri* ostidagi bandlar oynani oʻz
sahifasida ochadi. Sichqonchani parametr ustida tutib tursangiz, u nima qilishi koʻrsatiladi.

*OK* oʻzgarishlarni darhol qoʻllaydi va `navigator.ini` fayliga yozadi. *Bekor* ularni bekor qiladi.

![Sozlamalar oynasi Tasdiqlar sahifasida, sahifalar tabi tepada](shots/settings.svg)

## Tizim

![Sozlamalar oynasi Tizim sahifasida: parametrlar, vaqtinchalik jild, kutilmagan nosozlikda nima qilish, qotish xabari va root kirishi](shots/settings-system.svg)

- *Ichki muharrir* va *Ichki koʻruvchi*: `F4` va `F3` Navigatorning oʻz muharriri va koʻruvchisidan foydalanadi.
  Oʻchiq boʻlsa, ular `$EDITOR` va `$PAGER` da nomi berilgan dasturni ishga tushiradi.
- *Tizim almashinuv buferini ishlatish*: ish stolining almashinuv buferidan nusxa olinadi va unga qoʻyiladi.
  Oʻchiq boʻlsa, Navigator oʻzining almashinuv buferini yuritadi.
- *Yashirin fayllarni koʻrsatish*: yangi panel yashirin fayllarni koʻrsatadi. `Ctrl+H` bitta panelni
  almashtiradi.
- *Nusxa sinxronlash*: har bir nusxalangan fayl tayyor hisoblanishidan oldin diskka toʻliq yoziladi.
- *Ichki terminal*: `Ctrl+O` konsolni Navigator ichida koʻrsatadi. Oʻchiq boʻlsa, butun terminalni shellga
  beradi.
- *Buyruq oynasi katta* va *Buyruq oynalari modal*: alohida oynada ishga tushirilgan buyruq qanday ochilishi.
- *Vaqtinchalik jild*: vaqtinchalik fayllar qayerga yoziladi. Boʻsh boʻlsa, `$TMPDIR`.
- *Kutilmagan nosozliklar*: kutilmagan xato yo tafsilotlari bilan xabar koʻrsatadi, yo Navigatorni yopib,
  tafsilotlarni chop etadi.
- *Qotish xabari, keyin*: Navigator necha soniya javob bermay turishi mumkin, shundan keyin sababi `errors.log`
  fayliga yoziladi.
- *Root kirishi*: ruxsat rad etilgan qadamni root sifatida qayta bajarish usuli: `sudo` orqali, `pkexec`
  orqali yoki hech qachon.
- *Boʻshda root ochiq qolsin*: root kirishi oxirgi foydalanishdan keyin necha daqiqa ochiq turadi. Qarang:
  [Root sifatida ishlash](as-root.md).

## Ishga tushish

![Sozlamalar oynasi Ishga tushish sahifasida: ishga tushish va tugatish parametrlari](shots/settings-startup.svg)

- *Foydalanuvchi menyusini avto ochish*: Navigator ishga tushganda foydalanuvchi menyusi (`F2`) ochiladi.
- *Tarixni tozalash*: mahkamlanmagan tarix yozuvlari har ishga tushishda olib tashlanadi.
- *Bir soat faoliyatsizlikda chiqish*: bir soat davomida tugma bosilmasa yoki sichqoncha bosilmasa, Navigator
  yopiladi.
- *Ish stolini avto saqlash*: oynalar chiqishda saqlanadi va keyingi ishga tushishda qaytariladi.
- *Jildni saqlash*: faol panel buyruqdan keyin ham, tiklangan ish stolida ham oʻz jildini saqlaydi.

## Interfeys

![Sozlamalar oynasi Interfeys sahifasida: ekran parametrlari, tarix hajmi va maslahat kechikishi hamda til, ranglar, gliflar, belgilar, yoʻnalish, tablar va oynalar paneli](shots/settings-interface.svg)

- *Soat*, *Menyu satrini yashirish*, *Holat satrini yashirish*: menyu satridagi soat, `F10` bosilgunicha menyu
  satrining oʻzi va pastki satrdagi tugmalar satri.
- *Foydalanuvchi ekrani uchun ESC*: boʻsh buyruq satrida `Esc` keyingi tugmagacha konsolni koʻrsatadi.
- *Buyruq satrini yashirish* va *Buyruq satrini avto yashirish*: buyruq satrini doim yashirish yoki u boʻsh
  boʻlganda yashirish.
- *Blok qoʻyish kursori*: buyruq satrida blok shaklidagi kursor.
- *Muharrir joyini saqlash* va *Koʻruvchi joyini saqlash*: fayl oxirgi marta qoldirilgan oynada va oʻsha joyda
  qayta ochiladi.
- *Tahrirlash tarixini kuzatish*, *Koʻrish tarixini kuzatish*, *Jildlarni kuzatish*: `Alt+PgUp`, `Alt+PgDn` va
  `Alt+Backspace` koʻrsatadigan roʻyxatlarni yuritish.
- *Tarix hajmi*: har bir tarix roʻyxati nechta yozuvni saqlaydi.
- *Maslahat (ms)*: maslahat koʻrsatilishidan oldin sichqoncha qancha vaqt turishi; 0 boʻlsa, maslahat yoʻq.
- *Til*: sarlavhalar va xabarlar tili.
- *Ranglar*: terminalga nechta rang yuboriladi.
- *Gliflar*: terminal shriftida qanday belgilar bor deb hisoblanadi: oddiy ASCII, Unicode yoki Nerd Font
  piktogrammalari.
- *Dialog orti xira*: dialog ortidagi narsa xira chiziladi.
- *Belgilar*: bayroqchalar va radio tugmalar qanday chiziladi.
- *Matn yoʻnalishi*: chapdan oʻngga, oʻngdan chapga yoki til oʻqiladigan yoʻnalishda.
- *Varaqlar joyi*: bu oyna oʻz tablarini qayerda koʻrsatadi.
- *Oynalar paneli*: ochiq oynalar menyu satrida raqami bilan yoki sarlavhalari bilan roʻyxatlanadimi.

## Tasdiqlar

Har bir bayroqcha Navigatorni amaldan oldin soʻrashga majbur qiladi: bitta faylni oʻchirish, bir nechtasini
oʻchirish, boʻsh boʻlmagan jildni oʻchirish, faqat oʻqish uchun fayllarni oʻchirish, nusxalash nomini bergan
jildni yaratish, sudrab-tashlash, chiqish, muharrirda saqlash, xatchoʻpni oʻchirish va buyrugʻi hali ishlayotgan
buyruq oynasini yopish.

## Saqlagichlar

![Sozlamalar oynasi Saqlagichlar sahifasida: tanlangan va mavjud ekran saqlagichlari hamda ulardan biri ishga tushguncha vaqt](shots/settings-savers.svg)

Ekran saqlagichi tugma bosilmagan yoki sichqoncha bosilmagan vaqtdan keyin ekranni egallaydi.

- *Tanlanganlar* navbat bilan ishlaydi. *Qoʻshish* birini *Mavjudlar* dan koʻchirib keladi, *Olish* esa uni
  chiqarib tashlaydi.
- *Vaqt* qancha kutish kerakligini bildiradi, yoki *Hech qachon*.
- *Sichqoncha bilan chaqirish*: koʻrsatkichni yuqori oʻng burchakka olib borish saqlagichni darhol ishga
  tushiradi; u pastki oʻng burchakda turganda hech qaysi ishga tushmaydi.

## Mamlakat

![Sozlamalar oynasi Mamlakat sahifasida: sana formati, vaqt, haftaning birinchi kuni, taqvim va namuna](shots/settings-country.svg)

- *Sana formati*: sanalar yoziladigan tartib, yoki *Maxsus* va uning formati *Maxsus format* satrida yoziladi.
- *Vaqt*: 12 soatlik yoki 24 soatlik soat.
- *Hafta boshi*: taqvimlarda haftaning birinchi kuni.
- *Taqvim tizimi* va *Taqvim koʻrinishi*: Taqvim oynasi qaysi taqvimni koʻrsatadi va u Grigorian taqvim
  yonida turadimi.

*Namuna* tanlanganidek yozilgan sana va vaqtni koʻrsatadi.

## Muharrir/Koʻruvchi

![Sozlamalar oynasi Muharrir/Koʻruvchi sahifasida: muharrir parametrlari, koʻruvchi parametrlari, chetlar, tab oʻlchami, satr oxiri va zaxira kodlash](shots/settings-editor-viewer.svg)

Yangi muharrir yoki koʻruvchi oynasi nima bilan boshlanishi. Muharrirning koʻpchiligini bitta oyna uchun uning
*Parametrlar* menyusidan almashtirish mumkin.

Muharrir parametrlari:

- *Zaxira fayllarini yaratish*: `F2` bilan saqlash eski faylni `NAME.bak` sifatida qoldiradi.
- *Backspace chekinishni kamaytiradi*: yetakchi boʻshliqlarda `Backspace` yuqoridagi satrning chekinishigacha
  qaytadi.
- *Avtoqavslar*: `(`, `{` yoki `[` yozilganda uning juftligi ham yoziladi.
- *Avto chekinish*: `Enter` yangi satrni yuqoridagi satrdek chekintiradi.
- *Avto koʻchirish* va *Koʻchirishda tekislash*: oʻng chetdan oshib yozilgan satr koʻchiriladi, orqada qolgan
  satr esa chetgacha kengaytiriladi.
- *Vertikal bloklar*: bloklar ustunlar sifatida belgilanadi.
- *Optimal toʻldirish*: tab bekatiga yetadigan boʻshliqlar tab sifatida yoziladi.
- *Satrni ajratish* va *Ustunni ajratish*: kursor turgan satr va ustun ajratiladi.
- *Doimiy bloklar*: kursor siljiganda blok belgilangan holda qoladi. *Bloklar ustidan yozish*, bu oʻchiq
  boʻlganda: yozish va qoʻyish blokni almashtiradi.
- *Faylni qulflash*: muharrir oʻz faylida boshqa dasturlar koʻra oladigan qulfni ushlab turadi.
- *Tab tugmasi tab yozadi*: `Tab` boʻshliqlar oʻrniga tab belgisini yozadi.
- *Satr raqamlari*: satrlar chap tomonda raqamlanadi.
- *Til serveri*: yangi muharrir oʻz matnini `lsp.ini` unga nomlagan [til serveri](editor.md#til-serverlari)
  ga ochadi. Odatda oʻchiq, chunki u dastur ishga tushiradi.
- *Parametrlar paneli*: pastki ramka oynaning parametrlarini koʻrsatadi va bosish birini almashtiradi.

Koʻruvchi parametrlari: *Hex rejimi* fayllarni hex shaklida ochadi, *Satrlarni koʻchirish* uzun satrlarni
koʻchiradi, *Parametrlar paneli* esa muharrirnikidek.

- *Chap chet*, *Oʻng chet*, *Xatboshi*: [xatboshi formatlash](editor.md#chetlar) uchun chetlar.
- *Tab oʻlchami*: tabning kengligi.
- *Satr oxiri (muharrir)*: yangi faylga beriladigan satr oxiri.
- *Zaxira kodlash*: UTF-8 boʻlmagan faylni muharrir qanday kodlashda oʻqiydi.

## Koʻruvchi turlari

![Sozlamalar oynasi Koʻruvchi turlari sahifasida: F3 alohida koʻrsatadigan har bir fayl turi, uni yoqish bayroqchasi va fayl niqoblari](shots/settings-viewer-types.svg)

`F3` qaysi fayllarni matni oʻrniga boshqacha koʻrsatadi: Markdown, reStructuredText va HTML sahifa sifatida, PDF
matni sifatida, rasmlar rasm sifatida, CSV va TSV jadval sifatida, tuzilmali fayllar (JSON, YAML, TOML, XML)
daraxt sifatida. Har birida uni yoqish uchun bayroqcha va u qaysi fayllarga tegishli ekanini bildiruvchi
[fayl niqoblari](panels.md#fayl-niqoblari) satri bor. *SQLite bazalari* — baza sifatida ochiladigan fayllar niqobi.

## Fayl panellari

![Sozlamalar oynasi Fayl panellari sahifasida: panellarning xulq va koʻrinish parametrlari, oʻng tugma va jild sozlamalarini eslab qolish](shots/settings-file-manager.svg)

Xulq:

- *Jildni avto almashtirish*: panel yonidagi daraxtda kursorga ergashadi.
- *Ustunlardan sudrab-tashlash*: fayllarni sichqoncha bilan paneldan sudrab chiqarish mumkin.
- *Nusxalashdan keyin signal*: nusxalash tugaganda terminal qoʻngʻirogʻi jaranglaydi.
- *ENTER arxivni ochadi*: arxivda `Enter` uning ichiga jild sifatida kiradi.
- *ENTER disk obrazlarini ulaydi*: `.iso` yoki `.img` faylida `Enter` uni ulab, ochadi.
- *SPACE tanlovni almashtiradi*, *DEL fayl(lar)ni oʻchiradi*, *BS - yuqori jildga*: buyruq satri boʻsh
  boʻlganda bu tugmalar panelda ishlaydi.
- *←/→ tugmalarini ishlatish*: strelkalar, `Home` va `End` matni bor buyruq satrini tahrirlaydi. Oʻchiq
  boʻlsa, ular buni `Shift` bilan qiladi.
- *Panellarni avto yangilash*: jild diskda oʻzgarganda panel uni qayta oʻqiydi.
- *F8 Savatga koʻchiradi*: `F8` fayllarni oʻchirish oʻrniga Savatga koʻchiradi.
- *Boshqa fayllar ish stoliga*: dasturi belgilanmagan faylda `Enter` uni ish stolining ilovasida ochadi.
- *Kursor oxirgi joyiga qaytsin*: jildga qaytganda kursor qoldirilgan joyga qoʻyiladi.
- *Miller ustuni eni*: Miller koʻrinishida ustunning kengligi.

Koʻrinish:

- *Ustun sarlavhalari*: ustunlar ustidagi sarlavha satri.
- *Maʼlumot ajratkichi*: roʻyxat ostidagi jami qiymatlar ustida chiziq.
- *Belgi belgisi* va *Nishon*: belgilangan fayl nishon bilan belgilanadi va qaysi nishon.
- *Havola manzili satri*: panel ostidagi satr simvolik havola qayerga olib borishini koʻrsatadi.
- *Parametr bayroqlari*: pastki ramka panelning parametrlarini koʻrsatadi va bosish birini almashtiradi.
- *Git holati*: git ish daraxtida har bir faylning holati, sarlavhada esa tarmoq.

*Oʻng tugma* sichqonchaning oʻng tugmasi panelda nima qilishini tanlaydi: kontekst menyusini ochish yoki
fayllarni belgilash. *Jild sozlamalarini eslab qolish* qaysi jildlar oʻz saralash tartibi, koʻrinishi,
ustunlari va fayl niqobini saqlashini tanlaydi.

## Maʼlumot paneli

![Sozlamalar oynasi Maʼlumot paneli sahifasida: maʼlumot paneli koʻrsatadigan satrlar, hammasi belgilangan](shots/settings-drive-info.svg)

Maʼlumot paneli (`Ctrl+L`) qaysi satrlarni koʻrsatadi: jild nomi, uning jami qiymatlari, kursor ostidagi
fayl, tashuvchi tafsilotlari, hajmning oʻlchami, boʻsh joyi va yorligʻi, kompyuterning xotirasi va jildning
maʼlumot fayli.

## Panel standartlari

![Sozlamalar oynasi Panel standartlari sahifasida: saralash tartibi, roʻyxat ostidagi satrlar, chap panel va panel rejimi](shots/settings-panel-defaults.svg)

Yangi fayl menejerining panellari qanday boshlanishi.

- *Saralash* va *Teskari tartib*: fayllar roʻyxatlanadigan tartib.
- *Jild hajmi*: har bir jildning hajmi sanalib, koʻrsatiladi.
- *Joriy fayl*, *Tanlangan fayllar*, *Jami*, *Boʻsh joy*: roʻyxat ostidagi satrlar.
- *Fayllarni ajratish*: fayllar turi boʻyicha ranglanadi.
- *Avval bajariladiganlar* va *Avval arxivlar*: bu fayllar boshqalardan oldin roʻyxatlanadi.
- *Yangi menejerda chap panel boʻladi*: fayl paneli, maʼlumot paneli, daraxt yoki hech narsa.
- *Panel rejimi*: oddiy, batafsil yoki roʻyxat koʻrinishi.

## Ustunlar

![Sozlamalar oynasi Ustunlar sahifasida: disk, fayl qidiruvi va arxiv uchun ustunlar](shots/settings-column-defaults.svg)

Panel batafsil koʻrinishida qaysi ustunlarni koʻrsatadi; uch xil roʻyxat uchun alohida belgilanadi. `Alt+K`
ularni bitta panel uchun oʻzgartiradi; qarang: [Ustunlarni sozlash](panels.md#ustunlarni-sozlash).

- *Disk*: diskdagi yoki serverdagi jild. Ustunlar: *Oʻlcham*, *Atributlar*, *Havolalar* (faylning nechta nomi
  bor), *Egasi* va *Sana*.
- *Qidiruv*: [Faylni topish](panels.md#faylni-topish) panelni toʻldiradigan roʻyxat. Ustunlar xuddi shunday.
- *Arxivlar*: arxiv ichida. *Asl hajm*, *Siqilgan hajm*, *Nisbat* (qanchalik siqilgan), *Atributlar*, *Egasi*
  va *Sana*.

## Ajratish

![Sozlamalar oynasi Ajratish sahifasida: panellar ranglaydigan beshta guruhning fayl niqoblari](shots/settings-highlight-groups.svg)

Panellar ranglaydigan beshta guruhning [fayl niqoblari](panels.md#fayl-niqoblari): *Rasmlar*, *Audio va video*,
*Hujjatlar*, *Manba kodi* va *Vaqtinchalik*. Guruh niqobiga mos fayl, panel uchun *Fayllarni ajratish*
belgilangan ekan, shu guruhning rangida roʻyxatlanadi. Ranglarning oʻzi mavzuniki boʻlib, *Parametrlar >
Ranglar* ostida oʻzgartiriladi ([Ranglar](customizing.md#ranglar)).

Bu guruhlar panellardagi nomlarni ranglaydi; koʻruvchi va muharrirda fayl ichidagi matn qaysi ranglarni
olishi `highlight.ini` da belgilanadi ([Sintaksisni ajratish](editor.md#sintaksisni-ranglash)).

## Aloqa

![Sozlamalar oynasi Aloqa sahifasida: ulanishlar vaqtlari, olingan fayllar, ish stoli integratsiyasi, ssh parametrlari va xabarnomalar](shots/settings-remote.svg)

- *Keep-alive har*: serverga ulanishni ochiq tutish uchun xabar qanchalik tez-tez yuboriladi.
- *Ulanish kutadi*: server javobini qancha kutish kerak.
- *Boʻsh ulanishni yopish*: ishlatilmayotgan ulanish qancha vaqt ochiq turadi.
- *Oʻzgarish tekshiruvi har*: serverdagi jild oʻzgarishlari qanchalik tez-tez tekshiriladi.
- *Dastur oʻzgartirgan olingan fayl qaytadi*: bunday fayl qayta yuklanadimi: soʻralgandan keyin, doim yoki
  hech qachon.
- *Ish stoli integratsiyasi*: hajmlar, havolalar va fayllarni ochish uchun qaysi ish stolining xizmatlaridan
  foydalaniladi.
- *Masofaviy shell ssh parametrlari*: har bir masofaviy shellning `ssh` buyrugʻiga qoʻshiladigan soʻzlar.
- *Uzoq amal kuzatilmay tugaganda xabar berish*: terminal fonda boʻlganda uzoq amal tugagani ish stoliga
  qanday bildiriladi.

## Vositalar

![Sozlamalar oynasi Vositalar sahifasida: age identifikatsiya fayllari hamda jarayonlar roʻyxati, xizmatlar va tizim monitori qanchalik tez-tez oʻqiydi](shots/settings-tools.svg)

- *Age identifikatsiya fayllari*: `age` shifrni ochadigan kalit fayllari.
- *Jarayonlar oʻqiladi har*, *Xizmatlar oʻqiladi har*, *Tizim monitori oʻqiydi har*: bu oynalar qanchalik
  tez-tez yangilanadi.
- *Xizmatlar menejeri*: Xizmatlar oynasi qaysi xizmatlar menejeri bilan gaplashadi.
- *F3 jurnal satrlari*: `F3` xizmat jurnalining qancha qismini ochadi.
