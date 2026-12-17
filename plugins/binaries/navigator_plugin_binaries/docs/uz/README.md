# Binar fayllar

Binar fayllar plagini bajariladigan fayl yoki kutubxona nima ekanini koʻrsatadi. Bunday faylda `F3` uni daraxt sifatida ochadi, xuddi `F3` JSON faylining maʼlumotlarini koʻrsatgani kabi: shoxni `Enter` yoki `Right` bilan oching, `F7` bilan qidiring, qiymatni `Ctrl+Shift+C` bilan nusxalang. `Shift+F3` faylning baytlariga oʻtadi, `Alt+F3` esa boshidanoq baytlarni koʻrsatadi.

Fayl nomidan emas, birinchi baytlaridan taniladi, shuning uchun kengaytmasiz dastur ham ochiladi:

| Turi | Qayerdan keladi |
|---|---|
| ELF | Linux, BSD tizimlari va boshqa Unix tizimlarining aksariyati: dasturlar, `.so` kutubxonalari, `.o` obyektlari, yadro modullari |
| PE | Windows va EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS va iOS, jumladan bir nechta arxitekturani saqlaydigan universal fayllar |

## Daraxtda nima bor

- **Fayl**: yoʻli, hajmi va turi.
- **Sarlavha**: 32 yoki 64 bit, baytlar tartibi, protsessor, turi (dastur, kutubxona, obyekt), kirish nuqtasi. ELF uchun dastur interpretatori (dinamik bogʻlovchi).
- **Dastur sarlavhalari**, **Seksiyalar** (ELF, PE), **Yuklash buyruqlari** va **Segmentlar** (Mach-O): har bir qism faylda va xotirada qayerda joylashgani.
- **Dinamik** (ELF): unga kerakli kutubxonalar, uning oʻz sonameʼi va ishga tushirish yoʻllari.
- **Kerakli kutubxonalar**: u yuklaydigan har bir kutubxona va u shu kompyuterda qayerdan topilishi yoki *topilmadi*. ELF uchun bu dinamik bogʻlovchi qiladigan ishdir: ishga tushirish yoʻllari, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` va standart kataloglar, faqat oʻsha protsessor va oʻsha razryaddagi kutubxona olinadi. **Yuklangan barcha kutubxonalar** kutubxonalarning oʻz ehtiyojlarini ham kuzatadi, `ldd` qilgani kabi, hech narsani ishga tushirmasdan. Windows fayli uchun faqat uning oʻz katalogi koʻrib chiqiladi.
- **Simvollar**, **Dinamik simvollar** (ELF, Mach-O), **Importlar** va **Eksportlar** (PE): har bir nom, uning turi va manzili, yoki uni boshqa kutubxona taqdim etsa, *aniqlanmagan*.
- **Satrlar**: fayldagi oʻqiladigan matn ketma-ketliklari, `strings` topgani kabi, har biri oʻz siljishi ostida.
- **Muammolar**: fayl shikastlangan yoki kesilgan boʻlsa, oʻqib boʻlmagan narsalar. Oʻqib boʻlgan narsalar baribir koʻrsatiladi.

Katta fayl *Fayl oʻqilmoqda* oynasi ostida oʻqiladi, uni `Esc` bekor qiladi. Faqat diskdagi fayllar shu tarzda oʻqiladi; boshqa diskda `F3` baytlarni koʻrsatadi.

Panelning oʻng tugma menyusida (*Plaginlar* ostida) bajariladigan fayl yoki kutubxonada *Binar maʼlumot* bor, u `F3` baytlarni koʻrsatishga sozlangan boʻlsa ham daraxtni ochadi.

## Sozlamalar

`Parametrlar > Sozlamalar > Binar fayllar`:

| Sozlama | Nima qiladi |
|---|---|
| *F3 bajariladigan fayl maʼlumotini ochadi* | Oʻchiq boʻlsa, `F3` binar faylning baytlarini har qanday fayldagi kabi koʻrsatadi; oʻng tugma menyusi (*Plaginlar* ostida) baribir daraxtni ochadi |
| *Eng qisqa satr* | Satr deb hisoblanadigan ketma-ket belgilarning eng kam soni (dastlab 6) |
| *Roʻyxatdagi eng koʻp satr* | Daraxt saqlaydigan satrlarning eng koʻp soni (dastlab 50000); 0 hech birini koʻrsatmaydi va tezroq oʻqiydi |
