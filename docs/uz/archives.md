# Arxivlar

Navigator arxivni jild sifatida koʻrsatadi: zip yoki tar faylida `Enter` uning ichiga kiradi, undagi fayllarni esa
boshqalari kabi koʻrish va tashqariga nusxalash mumkin. Bu sahifa arxivlarni ochish, yaratish va chiqarish haqida.

## Arxivni ochish

![Panelda batafsil koʻrinishda ochilgan zip fayl: uning jildlari va fayllari oʻlchami, siqilgan oʻlchami, siqish darajasi va sanasi bilan hamda kursor turgan faylning siqilgan oʻlchami va darajasi](shots/open-archive.svg)

Arxivda `Enter` yoki `Ctrl+PgDn` uning ichiga kiradi; uning yuqorisidagi `..` tashqariga qaytaradi. `Enter` arxivni
nomidan taniydi: `.zip`, `.tar.gz`, `.7z`, `.deb` va shu kabilar. *Fayl > Arxiv > Arxivni ochish* yoki `Ctrl+PgDn`
kursor turgan faylni nomidan qatʼi nazar arxiv sifatida ochadi; statik kutubxona (`.a`) yoki `Enter` ishga tushiradigan
AppImage ichiga shunday qaraladi. Sozlamalarning [Fayl panellari](settings.md#fayl-panellari) sahifasida *ENTER arxivni
ochadi* belgisi olingan boʻlsa, faqat `Ctrl+PgDn` ochadi.

Ichkarida `F5` fayllarni tashqariga nusxalaydi. Format oʻzgartirishga imkon bersa, `F8` fayllarni oʻchiradi va
fayllarni ichkariga nusxalash ham mumkin. Batafsil koʻrinish har bir faylning siqilgan oʻlchamini va qanchaga
siqilganini koʻrsatadi.

| Format | Nima kerak | Oʻzgartirish mumkinmi |
|---|---|---|
| ZIP, TAR va gzip, bzip2 yoki xz bilan siqilgan TAR | Hech narsa | Ha |
| gzip, bzip2, xz yoki lzma bilan siqilgan yakka fayl | Hech narsa | Faqat shu bitta fayl |
| zstd bilan siqilgan TAR yoki yakka fayl | `zstd` dasturi, Python 3.14 dan oldin | Ha; yakka fayl boʻlsa, faqat shu fayl |
| 7Z | 7-Zip (`7z`, `7zz` yoki `7za`) | Ha |
| RAR | `unrar` yoki 7-Zip ning `7z` yoki `7zz` | Faqat RARLAB ning `rar` i bilan |
| Debian va RPM paketlari, CPIO, statik kutubxonalar (`.a`) | Hech narsa | Yoʻq |
| SquashFS tasvirlari va AppImage lar | squashfs-tools dagi `unsquashfs` | Yoʻq |

Dastur yetishmasa, `Enter` faylni ishga tushirish oʻrniga qaysi birini oʻrnatish kerakligini aytadi. Parolli arxiv
parol soʻraydi.

## Arxivni tekshirish

Arxiv ichida *Fayl > Arxiv > Arxivni tekshirish* tanlangan fayllarni oxirigacha oʻqiydi va har birini tekshiradi
yoki kursor `..` da turib hech narsa belgilanmagan boʻlsa, butun arxivni. Tekshiruvdan oʻtmagan fayl nomlanadi.
[Chiqarish](#fayllarni-chiqarish) oynasidagi *Faqat tekshirish* ham xuddi shuni tashqaridan qiladi.

## Arxiv yaratish

`Shift+F1` yoki *Fayl > Arxiv > Arxiv yaratish* tanlanganni yangi arxivga joylaydi.

![Arxiv yaratish oynasi: arxivning nomi, turi, siqish va uchta parametr](shots/create-archive.svg)

- *Arxivga* arxivning nomi. Satr ikkinchi panelning jildida ochiladi; jildsiz nom arxivni joriy jildda yaratadi.
  *Daraxt* jildni daraxtdan tanlaydi. Arxiv allaqachon bor boʻlsa, unga qoʻshish yoki almashtirish soʻraladi.
- *Arxiv turi* formatni tanlaydi. Nomning oxiri turga mos keladi, oxirini yozish esa turni tanlaydi. Oʻrnatilmagan
  dastur kerak boʻladigan tur xira koʻrsatiladi, qaysi dastur ekanini tugmalar ustidagi satr aytadi.
- *Siqish* vaqtni hajmga almashtiradi, *Yoʻq* dan *Ultra* gacha. Formatda yoʻq darajalar xira koʻrsatiladi; oddiy
  TAR da hech biri yoʻq.
- *Parol* arxivni shifrlaydi. U 7-Zip oʻrnatilgan boʻlsa ZIP va 7Z uchun, shuningdek RAR uchun mavjud. Uni ikkinchi
  marta yozish soʻraladi.

Parametrlar:

- *Yoʻllarni saqlash* arxiv ichida har bir faylning faqat nomini emas, jildlarini ham saqlaydi.
- *Koʻchirish* fayllar arxivga joylangach ularni oʻchiradi.
- *Havolaga oʻt* havolaning oʻzini emas, u koʻrsatgan narsani joylaydi.

## Fayllarni chiqarish

![Fayllarni chiqarish oynasi: qayerga chiqarish, belgilangan Yoʻl nomlari bilan chiqarish, Faqat tekshirish va OK, Bekor, Daraxt va Yordam tugmalari](shots/extract.svg)

Arxivda `Shift+F2` yoki *Fayl > Arxiv > Arxivni chiqarish* uni siz nomlagan jildga ochadi. Arxiv ichida *Bu yerga
chiqarish...* tanlanganni chiqaradi.

- *Yoʻl nomlari bilan chiqarish* arxivdagi jildlarni yaratadi. Usiz har bir fayl toʻgʻridan-toʻgʻri manzil jildga
  tushadi.
- *Faqat tekshirish* arxivni xatolar uchun tekshiradi va hech narsa yozmaydi.

*Daraxt* manzil jildni daraxtdan tanlaydi.
